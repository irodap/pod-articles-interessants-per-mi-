# Guia editorial del podcast

Instruccions per a qui prepara l'entrega setmanal (la tasca programada de Claude).
El format dels fitxers és al `README.md`.

## Fonts de la setmana

Finestra: els 7 dies anteriors a l'execució.

| Butlletí | A Gmail | Reserva al web |
|---|---|---|
| UX Design Weekly (Kenny Chen) | El connector **no** el mostra: anar directament al web | https://uxdesignweekly.com/ (últim número) |
| UX Collective | `from:uxco@substack.com` | https://newsletter.uxdesign.cc/ |
| Mind the Product | `from:team@mindtheproduct.com subject:"MTP Digest"` (només el Digest) | https://www.mindtheproduct.com/ |
| Interactius – Liminal Thinkers | `from:hola@interactius.com` | https://www.interactius.com/miradas |
| Jeff Gothelf (Continuous Learning) | `from:jgothelf@substack.com` | L'enllaç "View this post on the web" del correu |
| The Design Compass (Gerry Scullion, This is HCD) | `from:thisishcd.com` | https://www.thisishcd.com/ |
| Design in government (blog de GOV.UK) | `from:gov.uk.blogs@notifications.service.gov.uk "Design in government"` | https://designnotes.blog.gov.uk/ |
| Services in government (blog de GOV.UK) | `from:gov.uk.blogs@notifications.service.gov.uk "Services in government"` | https://services.blog.gov.uk/ |

- Si un butlletí no surt a Gmail, buscar-lo al web. Si tampoc, indicar-ho al camp `missing` del resum.
- Els enllaços de seguiment (substack.com/redirect, hubspot) s'han de resoldre fins a l'article. Els de HubSpot
  són massa llargs per obrir-los: localitzar l'article pel títol a la reserva web.
- Interactius ja és en castellà.
- **Butlletins que són l'article.** Jeff Gothelf i The Design Compass no són llistes d'enllaços: cada número és
  un assaig propi. El número mateix és l'article candidat (títol, autor i enllaç a la versió web a `sources`), i
  s'hi apliquen els mateixos límits que a qualsevol altre. Els enllaços secundaris que porti només compten si
  passen el filtre.
- **Ritmes diferents.** Jeff Gothelf surt aproximadament cada dues setmanes: que una setmana no n'hi hagi és
  normal i no s'anota a `missing`. The Design Compass és setmanal i en Jordi s'hi va subscriure el 28 de desembre
  de 2026; el remitent exacte dels números es confirmarà amb el primer que arribi (cercar també
  `"Design Compass"`). Ignorar els correus de benvinguda, confirmació o promoció de cursos.
- **Blogs de GOV.UK.** Envien un correu per cada article nou (arriben a la pestanya Actualitzacions de Gmail,
  no a Social; la cerca per remitent els troba igualment). Cada correu és un article candidat: llegir-lo sencer
  al web del blog. Publiquen poc (Design in government, cada un o dos mesos; Services in government no publicava
  des de l'abril de 2025), de manera que el normal és que no hi hagi res i **no s'anota a `missing`**. Com a
  reserva, mirar cada setmana la portada de tots dos blogs per si hi ha un article dels darrers 7 dies que no
  hagi arribat per correu. Són la font principal del tema "Exemples de governs i sector públic".

## Què entra i què no

Entren: articles de lectura (i resums o transcripcions de vídeos) sobre UX, disseny, recerca, producte i IA aplicada al disseny.

No entren: enllaços patrocinats, portafolis, eines i recursos, premis, esdeveniments, cursos, ofertes de feina,
casos d'èxit o textos que acaben demanant contractar un servei, i enllaços de gestió del butlletí.

Un article que surt a més d'un butlletí es comenta una sola vegada (indicar tots dos a `via`).

### Enllaços a podcasts i vídeos

No es pot escoltar àudio ni veure vídeo: només compta el text que hi hagi a la pàgina.

- **Amb transcripció completa** (o un resum escrit extens): es tracta com qualsevol article i pot tenir "A fondo".
- **Només amb notes de l'episodi** (descripció, llista de temes): pot sortir al resum en una o dues frases,
  dient que és un podcast o un vídeo i que el comentari es basa en les notes. Mai té "A fondo". S'indica també
  a `skipped` ("podcast sense transcripció: comentat a partir de les notes").
- Un article de lectura passa sempre davant d'un podcast o vídeo sense transcripció.
- No es reconstrueix ni s'inventa el que s'hi diu a partir de les notes, i no es fa cap versió traduïda de l'episodi.

## Temes prioritaris

Aquests temes defineixen què és "rellevant", tant per al resum com per als "A fondo". Tots pesen igual:

1. Disseny de serveis i UX estratègic.
2. Orientació al negoci i presa de decisions estratègiques.
3. Mesurar l'èxit i l'impacte de negoci.
4. Recerca d'usuari eficient i pragmàtica.
5. Millora de la metodologia i del procés de disseny i creació de productes, serveis o experiències,
   especialment amb l'aplicació de la IA.
6. Exemples de governs i sector públic.
7. Com la IA pot millorar la relació amb usuaris i ciutadans (experiència de client): xatbots, web agèntica, etc.

Com s'apliquen:

- Un article que toca un o més d'aquests temes passa davant de qualsevol altre. Com més temes toca i més
  directament, més amunt.
- Un article que no en toca cap només entra al resum si falten articles per arribar a 8, i mai té "A fondo".
  Això inclou temes que abans es prioritzaven, com els sistemes de disseny o l'ofici visual, tret que
  l'article els tracti des d'un dels set temes (per exemple, l'impacte de negoci d'un sistema de disseny).
- En cas d'empat, passa davant el que surt a més d'un butlletí o n'encapçala un, i després el més aplicable
  a un equip petit d'UX i disseny de serveis del sector públic.

## Entrega de cada setmana

1. **Resum setmanal** (`order: 0`, fitxer `AAAA-MM-DD-resumen-semanal.md`): els 8–10 articles més rellevants
   segons els temes prioritaris, agrupats per idees comunes, amb una lectura pròpia de què els connecta i,
   al final, quins val la pena llegir sencers. Uns 1.100–1.400 paraules.
2. **Dos o tres episodis "A fondo"** (`order: 1, 2, 3`, fitxer `AAAA-MM-DD-a-fondo-N-tema.md`): un per a cadascun
   dels articles que millor encaixen amb els temes prioritaris. Uns 1.000–1.400 paraules cadascun.
   Només es pot fer "A fondo" d'un article que s'ha pogut llegir sencer.

## Com s'escriu

- En castellà, pensat per a l'oïda: frases curtes, sense parèntesis, sense URL, sense taules ni llistes.
  Els títols en anglès es diuen traduïts al text; l'original va a `sources`.
- Sempre s'anomena l'autor i el mitjà. L'enllaç a l'original va a `sources`; no cal dir-ho en veu a cada episodi.
- **Entrada molt breu.** L'únic oient és en Jordi i ja coneix el format i els seus límits. Cada episodi comença
  amb una sola frase que diu el tema (i, al resum, la setmana) i entra directament en matèria. No s'explica què és
  l'episodi, com s'ha fet, quants butlletins s'han revisat, que és una anàlisi i no una lectura, ni que els
  enllaços són a les notes. Les incidències (butlletí no trobat, article de pagament) es diuen en mitja frase
  allà on toquen i es detallen a `missing` o `skipped`.

### Límits que no es poden passar

Els episodis són **anàlisi pròpia**, no una reproducció dels articles:

- No es tradueix ni es llegeix cap article, ni sencer ni per fragments.
- El que diu l'article s'explica amb paraules pròpies i breument: la tesi i les idees clau en poques frases.
  No es recorre l'article secció per secció ni se'n segueix l'ordre.
- Com a màxim una cita literal per article, de menys de 15 paraules; millor cap.
- L'episodi no ha de substituir la lectura de l'original: ha de fer venir ganes de llegir-lo.
- Articles de pagament o només per a membres: es comenta només la part oberta i s'indica a `skipped`.
  No es busca cap manera de saltar-se el mur de pagament.

### Estructura d'un "A fondo"

La durada ve de l'anàlisi, no de reproduir més contingut:

1. Entrada: una sola frase amb el tema. Sense avisos ni explicacions del format.
2. Qui escriu i què defensa, en poques frases.
3. Cinc o sis preguntes pròpies que vagin al moll de l'os, cadascuna amb una resposta raonada. Per exemple:
   és un problema nou o un de vell amb un altre nom? Quin és exactament el mecanisme? Quina evidència ho sosté
   i qui hi té interès? Què hi falta o què no es pregunta l'autor? On no s'aplica? Què costa de veritat aplicar-ho?
   Com encaixa amb els altres articles de la setmana?
4. Distingir sempre què diu l'autor de què és opinió pròpia ("mi lectura es…", "yo añadiría…").
5. Aplicació pràctica per a un equip petit d'UX i disseny de serveis del sector públic, incloent el cas de
   treballar amb proveïdors externs o per a tercers.
6. Tancament: què me n'emporto i una sola acció concreta per provar.

## Publicació

1. Crear els fitxers a `episodes/`, fer commit i push a `main`.
2. Esperar que el workflow **Podcast** acabi (`gh run list`) i comprovar a `docs/episodes.json` que hi són tots.
3. Si un episodi falla, mirar el registre (`gh run view --log-failed`), corregir i tornar a pujar.
