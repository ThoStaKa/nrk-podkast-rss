# Changelog

Endringer i denne forken av langtind/nrk-podkast-rss.

## Samlefeed for dokumentar

- Ny feed `f/kategori-dokumentar.xml` med de 100 nyeste episodene fra alle
  podkaster i kategorien «Dokumentar».
- Episodetitlene får podkastnavnet foran.
- Nye innstillinger: `COLLECTIONS` og `COLLECTION_KEEP`.
- Ny funksjon `collection_feed()`. Bygger på cachen, uten ekstra API-kall.
- Feeden vises også i `index.html` og `feeds.json`.

## Nyhetsmorgen (radioserie)

- Ny feed `f/nyhetsmorgen.xml`. Nyhetsmorgen finnes ikke i podkastkatalogen,
  så den hentes fra seriekatalogen og programmanifestet.
- Tar med de spillbare blant de 30 nyeste sendingene.
- Nye innstillinger: `RADIO_SERIES` og `RADIO_KEEP`.
- Ny funksjon `radio_feed()`. Caches ikke.
- `build_rss()` kan nå angi lydtype per episode: `audio/mpegurl` for HLS,
  ellers `audio/mpeg` som før.
