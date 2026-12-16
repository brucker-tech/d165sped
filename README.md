# D165 Special Education — district section site

Static site (no build step needed to host). Edit `assets/config.js` to change the people families
contact, the notice band, the documents on the Resources page, and the community resources list —
nothing in that file needs a rebuild.

- Pages: index (overview), child-find, proportionate-share, resources
- Embedded in Edlio via iframe; pages report their height to the parent page (`assets/embed.js`).
- `build.py` regenerates the HTML pages from one shared template: `python3 build.py`
- Prose lives in `build.py`; contacts, documents and link lists live in `assets/config.js`.

Live at https://sped.marengo165.org (DNS: CNAME sped -> brucker-tech.github.io).
