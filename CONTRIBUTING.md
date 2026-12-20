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

## API Design 2.0 qualification

Vectorization is required for 10/10 across the package. Pass a vector of strings directly to List. Build tabular labels with data.table or Polars expressions. Keep explicitly styled inline content and mixed blocks intact.
Avoid per-row constructor loops and nested copies of the same constructor.
Keep loops for genuinely different objects and sequential work. Verify the
ordered results against explicit construction in both installed hosts.
The source and rendered-site checks include passing and failing examples.

A 10/10 rating requires both checks to pass on the same revision. From the
repository root with Python 3.10+ and Rscript on PATH, run the first command
before review and the second after a strict documentation build.

~~~sh
python docs-site/check_api_design.py
python docs-site/check_api_design.py --site docs-site/site
~~~

In R and Python, spell structured settings in PascalCase and show the matching
constructor at the call site. Name its fields. A helper, variable, raw mapping
or different constructor hides the contract. Name the fields of Metric, Reference, Disclosure, Citation, Footnote, Image, Link and Code.
Keep ordinary data arguments separate from configuration.

The checks parse source programs, README and guide examples, R help examples,
rendered code blocks and downloadable programs. They run positive and negative
controls in both languages. Fix the originating example or generator and rebuild.
Record both counts and the revision with qualification evidence. Static checks
cannot validate runtime values or visual output. Keep the installed example
and rendering tests in the qualification run.
