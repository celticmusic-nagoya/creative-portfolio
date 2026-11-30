# Creative Portfolio

Selected Works 2026 — v10. Static site for GitHub Pages, main / root. No paid dependencies.

Public game title and battle screenshots were captured at 1600x900 in the player channel on 2026-11-30. The battle was staged with QA-only starting conditions; the cut-in is actual engine output. Source captures: runs 46367969099 and 46369179280. Original v9 PDF and reel recovered in run 46368917442; v9 base commit c96221c1eab6296293df6c02cfff8388f9bf9ce3. Original PDF parts are retained unchanged for preservation. The v10 PDF is a direct download, without JavaScript reconstruction.

Reproducible visual build: tools/rebuild-portfolio-visuals.py. See portfolio-v10.sha256 for verified deliverables. Showreel is a still-image edit, not a gameplay recording; WebM and MP4 sources are provided. No unpublished CG/BGM or private source. noindex is a crawler hint, not an access restriction.

## Release verification — 2026-11-30

- Released v10 media and PDF: `71304bf96c1085de96782785adb7b1710aceb38f` (PR #2); production case update: `39543bb1ee83b9f887328ab2f301e55f4eeae0d0` (PR #3).
- [Live audit](https://github.com/celticmusic-nagoya/creative-portfolio/actions/runs/46376563724): six published asset SHA-256 matches; Chromium desktop and mobile emulation at 1440, 390, 320 px; case expansion and PDF download passed; no JavaScript page errors. Showreel playback start verified on desktop.
- [Link and responsive QA](https://github.com/celticmusic-nagoya/creative-portfolio/actions/runs/46374467072): 17 external URLs returned HTTP 200; all three local site fragment targets checked.
- YouTube oEmbed verified the official Glendalough channel and titles: The Gravel Walks, The Congress, The Merry Blacksmith. Actual third-party video playback and physical Android/iOS devices remain unverified; HTTP success alone is not playback proof.
- Keep the v9 source parts, v10 PDF and media checksums unchanged for rollback. No application has been submitted by this project.

## v11 — game-company submission focus

Game-first portfolio with the public 2D RPG, system-design cases (#56, #59, #63), release management (#584), and the 3D transition clearly labeled work in progress. Supporting web application and official game site remain; music appears only as a supplementary sound-design skill. Case counts reflect historical merged PR evidence, not a new full-game regression. No unpublished art/audio or private sources. The five-page print source is tools/portfolio-v11-print.html. v10 PDF, media, SHA256 manifest and original v9 parts are retained unchanged; v11 has separate reel and PDF files.
