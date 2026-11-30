# DCOMP320 Studio (browser GUI)

A black, white, navy and off-white interface with the Limkokwing logo. The algorithms are the
project's own Python files, running in the page through Pyodide (Python compiled to WebAssembly).
Pyodide is bundled in `pyodide/`, so nothing is downloaded from a CDN and no `pip install` is needed.

## Host it on Netlify
**Drag and drop (quickest):** open https://app.netlify.com/drop and drop the `site` folder
(or `DCOMP320_Studio_Netlify.zip`). Netlify gives you a public link.

**From GitHub:** push the project, then in Netlify choose Add new site > Import an existing project,
pick the repository, and set *Publish directory* to `site` (leave the build command empty).
`netlify.toml` in the project root already sets this.

## Run it in IntelliJ IDEA
1. Open the project folder in IntelliJ.
2. Pick ONE of these:
   - **Built-in web server (IntelliJ Ultimate / WebStorm):** right-click `site/index.html`
     > Open in > Browser > Chrome (or Built-in Preview). Works without Python.
   - **Python server (any IntelliJ with Python installed):** open the Terminal tab and run
     `python site/serve.py`. It needs only Python itself, not matplotlib or pip packages.
   - **Node:** `npx serve site` (if Node.js is installed).
3. The page must be opened from `http://localhost...`; double-clicking `index.html` (a `file://` address) will not start the Python engine.

## Keep it in sync
After changing anything in `algorithms/` or `reporting.py`, run `python build_site.py` to copy
the files into `site/py/`, then `python site/check_site.py` to confirm everything matches.
