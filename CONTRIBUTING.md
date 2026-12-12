# Contributing

Use the [documentation index](docs/README.md). Keep TextEngine independent of local sibling repositories. Do not add scientific estimation or another editor framework. Shared contract changes must be reflected in R, Python, and browser admission. Use matching explicit Params names.

Build the browser runtime from the repository root with `npm ci` and `npm run build`. That writes the same runtime into `inst/assets` and `python/textengine/assets`. Install packages into isolated libraries, not a shared application runtime.

```text
python -m pip install --upgrade build twine
python -m build --outdir dist
python -m twine check --strict dist/*
python dev/checks/test-installed.py
R CMD INSTALL --no-multiarch --library=<fresh-R-library> .
Rscript dev/checks/test-installed.R <repo> <fresh-R-library>
```

Set `TEXTENGINE_PYTHON` to the interpreter that has `textengine` installed when R runs the slide witness. Preserve native transactions, exact decimal text, and stable identities. Keep evidence and generated documents outside source.

Publish through a normal non-force Git update. Do not commit node_modules, caches, browser state, or credentials.
