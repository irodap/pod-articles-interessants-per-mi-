# pod-articles-interessants-per-mi-

Podcast personal d'articles d'UX, disseny i producte. Cada setmana s'hi afegeixen
guions en castellà a partir dels butlletins; GitHub Actions els converteix en àudio
i actualitza el feed.

- Feed: https://irodap.github.io/pod-articles-interessants-per-mi-/feed.xml
- Àudio: es publica a GitHub Pages (`/audio/`); l'arxiu complet és a la release `audio` i no es desa al repositori

## Com funciona

1. S'afegeix un fitxer a `episodes/` (un per episodi).
2. El workflow `Podcast` genera l'MP3 amb `edge-tts`, el puja a la release `audio`,
   desa l'estat a `docs/episodes.json` i publica `docs/feed.xml` a GitHub Pages.
3. Un episodi només es torna a generar si el seu fitxer canvia.

## Format d'un episodi

Nom del fitxer: `AAAA-MM-DD-identificador.md` (minúscules, sense espais ni accents).

```markdown
---
title: "Resumen semanal · 14 de diciembre de 2026"
date: 2026-12-14
order: 0            # 0 = primer del dia al feed; 1, 2, 3… per a les lectures
summary: "Una frase que descriu l'episodi."
voice: es-ES-AlvaroNeural   # opcional
sources:            # articles originals, surten a les notes de l'episodi
  - title: "Títol de l'article"
    url: "https://…"
    author: "Autor"
    via: "UX Collective"
skipped:            # opcional: articles omesos i per què
  - "Títol — només per a membres de Medium"
missing:            # opcional: butlletins no trobats
  - "No se ha encontrado el boletín de …"
---
Text que es llegirà en veu alta, en prosa, sense URL ni taules.
```

## Configuració única

A **Settings → Pages**, a *Source*, cal triar **GitHub Actions**.
