#!/usr/bin/env python3
"""Genera l'àudio dels episodis nous i reconstrueix el feed RSS.

Cada fitxer episodes/*.md és un episodi: capçalera YAML + text a llegir.
- L'MP3 es genera amb edge-tts i es puja com a fitxer de la release "audio"
  (així el repositori no creix amb cada episodi).
- L'estat (mida, durada, URL) es desa a docs/episodes.json.
- El feed es publica a docs/feed.xml (GitHub Pages).
"""
import asyncio
import datetime as dt
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from email.utils import format_datetime
from pathlib import Path

import edge_tts
import yaml
from mutagen.mp3 import MP3

ROOT = Path(__file__).resolve().parent.parent
EPISODES = ROOT / "episodes"
DOCS = ROOT / "docs"
STATE = DOCS / "episodes.json"
OUT = ROOT / "out"

REPO = os.environ.get("GITHUB_REPOSITORY", "irodap/pod-articles-interessants-per-mi-")
OWNER, NAME = REPO.split("/")
SITE = f"https://{OWNER}.github.io/{NAME}"
RELEASE_TAG = "audio"
DEFAULT_VOICE = "es-ES-AlvaroNeural"
KEEP_EPISODES = 60  # màxim d'episodis al feed
AUDIO_BUDGET = 700 * 1024 * 1024  # GitHub Pages admet 1 GB; l'àudio antic queda a la release
AUDIO_DIR = DOCS / "audio"

SHOW_TITLE = "Artículos de UX e innovación"
SHOW_DESC = (
    "Resumen y lectura semanal, en castellano, de los artículos más relevantes "
    "de mis boletines de UX, diseño y producto. Feed personal generado "
    "automáticamente; cada episodio enlaza a los artículos originales."
)


def parse_episode(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        raise ValueError(f"{path.name}: falta la capçalera YAML")
    meta = yaml.safe_load(m.group(1)) or {}
    body = m.group(2).strip()
    if not meta.get("title") or not meta.get("date"):
        raise ValueError(f"{path.name}: calen 'title' i 'date'")
    meta["id"] = path.stem
    meta["body"] = body
    meta["hash"] = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    return meta


def to_speech_text(md: str) -> str:
    """Treu el format Markdown perquè la veu no llegeixi símbols ni URL."""
    t = md
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"^#{1,6}\s*(.+)$", r"\1.", t, flags=re.M)
    t = re.sub(r"^\s*[-*•]\s+", "", t, flags=re.M)
    t = re.sub(r"^\s*>\s?", "", t, flags=re.M)
    t = re.sub(r"[*_`]+", "", t)
    t = re.sub(r"\.\.+", ".", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


async def synth(text: str, voice: str, dest: Path) -> None:
    last = None
    for attempt in range(4):
        try:
            await edge_tts.Communicate(text, voice).save(str(dest))
            if dest.stat().st_size > 1000:
                return
            last = RuntimeError("àudio buit")
        except Exception as e:  # el servei de veu falla de tant en tant
            last = e
        await asyncio.sleep(10 * (attempt + 1))
    raise RuntimeError(f"No s'ha pogut generar l'àudio: {last}")


def upload(path: Path) -> None:
    exists = subprocess.run(
        ["gh", "release", "view", RELEASE_TAG, "-R", REPO], capture_output=True
    )
    if exists.returncode != 0:
        subprocess.run(
            ["gh", "release", "create", RELEASE_TAG, "-R", REPO, "--title",
             "Audio de los episodios", "--notes",
             "Archivos MP3 generados automáticamente."],
            check=True,
        )
    subprocess.run(
        ["gh", "release", "upload", RELEASE_TAG, str(path), "-R", REPO, "--clobber"],
        check=True,
    )


def notes_html(ep: dict) -> str:
    parts = []
    if ep.get("summary"):
        parts.append(f"<p>{html.escape(str(ep['summary']))}</p>")
    sources = ep.get("sources") or []
    if sources:
        items = []
        for s in sources:
            label = html.escape(str(s.get("title", s.get("url", ""))))
            extra = " — ".join(
                html.escape(str(s[k])) for k in ("author", "via") if s.get(k)
            )
            link = f'<a href="{html.escape(str(s.get("url", "")))}">{label}</a>'
            items.append(f"<li>{link}{' (' + extra + ')' if extra else ''}</li>")
        parts.append("<p>Artículos originales:</p><ul>" + "".join(items) + "</ul>")
    for key, label in (("skipped", "No incluidos"), ("missing", "Avisos")):
        vals = ep.get(key) or []
        if vals:
            lis = "".join(f"<li>{html.escape(str(v))}</li>" for v in vals)
            parts.append(f"<p>{label}:</p><ul>{lis}</ul>")
    return "".join(parts)


def pub_date(ep: dict) -> dt.datetime:
    d = ep["date"]
    if isinstance(d, str):
        d = dt.date.fromisoformat(d)
    # 'order' separa episodis del mateix dia: el 0 és el més recent al feed
    minutes = 30 - int(ep.get("order", 0))
    return dt.datetime(d.year, d.month, d.day, 6, max(minutes, 0), tzinfo=dt.timezone.utc)


def hms(seconds: float) -> str:
    s = int(round(seconds))
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def select_episodes(state: dict) -> list:
    """Episodis més recents que caben al pressupost d'espai de GitHub Pages."""
    chosen, total = [], 0
    for e in sorted(state.values(), key=lambda e: e["pub"], reverse=True):
        if len(chosen) >= KEEP_EPISODES or total + e["bytes"] > AUDIO_BUDGET:
            break
        chosen.append(e)
        total += e["bytes"]
    return chosen


def fetch_audio(eps: list) -> None:
    """Deixa a docs/audio els MP3 del feed (Pages els serveix com a audio/mpeg)."""
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    for e in eps:
        name = f"{e['id']}.mp3"
        dest = AUDIO_DIR / name
        if dest.exists():
            continue
        local = OUT / name
        if local.exists():
            dest.write_bytes(local.read_bytes())
        else:
            subprocess.run(
                ["gh", "release", "download", RELEASE_TAG, "-R", REPO,
                 "-p", name, "-D", str(AUDIO_DIR)],
                check=True,
            )


def build_feed(eps: list) -> str:
    x = html.escape
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" '
        'xmlns:content="http://purl.org/rss/1.0/modules/content/">',
        "<channel>",
        f"<title>{x(SHOW_TITLE)}</title>",
        f"<link>{SITE}/</link>",
        "<language>es</language>",
        f"<description>{x(SHOW_DESC)}</description>",
        f"<itunes:summary>{x(SHOW_DESC)}</itunes:summary>",
        "<itunes:author>Jordi</itunes:author>",
        "<itunes:explicit>false</itunes:explicit>",
        "<itunes:block>yes</itunes:block>",
        '<itunes:category text="Technology"/>',
        f'<itunes:image href="{SITE}/cover.png"/>',
        f"<image><url>{SITE}/cover.png</url><title>{x(SHOW_TITLE)}</title>"
        f"<link>{SITE}/</link></image>",
    ]
    for e in eps:
        pub = dt.datetime.fromisoformat(e["pub"])
        out += [
            "<item>",
            f"<title>{x(e['title'])}</title>",
            f'<guid isPermaLink="false">{x(e["id"])}</guid>',
            f"<pubDate>{format_datetime(pub)}</pubDate>",
            f"<description>{x(e.get('summary') or e['title'])}</description>",
            f"<content:encoded><![CDATA[{e['notes']}]]></content:encoded>",
            f'<enclosure url="{SITE}/audio/{x(e["id"])}.mp3" length="{e["bytes"]}" '
            f'type="audio/mpeg"/>',
            f"<itunes:duration>{hms(e['duration'])}</itunes:duration>",
            "<itunes:explicit>false</itunes:explicit>",
            "</item>",
        ]
    out += ["</channel>", "</rss>", ""]
    return "\n".join(out)


def main() -> int:
    DOCS.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    dry = "--feed-only" in sys.argv
    failed = []

    # un episodi desapareix del feed quan s'esborra el seu fitxer
    present = {p.stem for p in EPISODES.glob("*.md")}
    for gone in [k for k in state if k not in present]:
        del state[gone]

    for path in sorted(EPISODES.glob("*.md")):
        try:
            ep = parse_episode(path)
        except Exception as e:
            print(f"::error::{e}")
            failed.append(path.name)
            continue
        prev = state.get(ep["id"])
        if prev and prev.get("hash") == ep["hash"]:
            continue
        if dry:
            continue
        mp3 = OUT / f"{ep['id']}.mp3"
        text = to_speech_text(ep["body"])
        print(f"Generant {ep['id']} ({len(text)} caràcters)…", flush=True)
        try:
            asyncio.run(synth(text, ep.get("voice") or DEFAULT_VOICE, mp3))
            upload(mp3)
        except Exception as e:
            print(f"::error::{ep['id']}: {e}")
            failed.append(path.name)
            continue
        state[ep["id"]] = {
            "id": ep["id"],
            "hash": ep["hash"],
            "title": str(ep["title"]),
            "summary": str(ep.get("summary") or ""),
            "notes": notes_html(ep),
            "pub": pub_date(ep).isoformat(),
            "bytes": mp3.stat().st_size,
            "duration": MP3(str(mp3)).info.length,
        }

    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    eps = select_episodes(state)
    if not dry:
        fetch_audio(eps)
    (DOCS / "feed.xml").write_text(build_feed(eps), encoding="utf-8")
    (DOCS / ".nojekyll").touch()
    print(f"Feed amb {len(eps)} episodis: {SITE}/feed.xml")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
