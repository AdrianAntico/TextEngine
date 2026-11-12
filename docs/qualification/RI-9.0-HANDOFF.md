# RI 9.0 TextEngine handoff

Slide contract `slides/1` for TextEngine. This file is the recovery note for the assignment in `BRIEF-TextEngine`. It is not a Product-Ready 10 claim.

## Identity

- Repository: TextEngine
- Base SHA: `de47e013dc8c43d9c9e30705036f87ccc8002175` (tree at start `dae8f7c42a4f7fb3955450560d4bf544fc3cb299`)
- Base subject: Add document font selection and an editor readiness signal (2026-11-10)
- Branch: `grok/ri90-textengine-slides`
- Main moved during the work: no, at the time this note was written. Re-check `git fetch origin main` before any fast-forward.
- Engine version: 2.2.0 (unchanged)
- Publication: non-force fast-forward of this branch onto `main` only when `main` is still the base SHA. Never force-push.

## What is done

Native editable PowerPoint text, not a second document model.

- `PptxFrameParams`, `SlideExportParams`, and `SlideTargetParams` in Python and R. Unknown fields refuse. Frame values are integers in EMU. R requires integer literals (`457200L`) because R doubles are not integers; whole doubles are refused there. Python refuses `float`, `bool`, and `None`.
- `AddToSlide` writes one component onto a python-pptx `Slide` or, from R, a `SlideTargetParams` deck. It does not add slides or change slide size, masters, or other shapes. A target file is replaced atomically.
- `Export` gains `format=None`. `.html` is the previous HTML carrier and still returns the path. `.pptx` or `format="pptx"` writes one 16:9 slide (12192000 by 6858000 EMU), default frame inset by 457200 EMU, and `<name>.slides.json`.
- Mapping follows contract section 5.3: run properties, real `a:buChar` / `a:buAutoNum` with level and `startAt`, headings from the CSS scale, metric value copied as the supplied decimal text, LaTeX kept as editable monospace text, and a caller PNG placed beside the first equation when `SlideExportParams(picture=...)` is set. `normAutofit` is off and wrap is square. Overflow raises `SLIDES_TEXT_OVERFLOW` and does not shrink type.
- `SlideExportParams.values` is accepted and ignored. The manifest says `"values": "ignored"`. Metric text is always the exact supplied string.
- The native document is embedded at `/customXml/item1.xml` when `sidecar=TRUE`. LibreOffice 24.2.7.2 drops that part on re-save. The `.slides.json` sidecar remains.
- R validates natively, `Save`s the component, and runs `python -m textengine.slides` through `system2`. The manifest `executor` is `python`. On this R 4.3.3, `system2` passes arguments through a shell that strips JSON quotes, so R applies `shQuote` only after a probe shows that behavior.
- Optional extra: `pip install textengine[slides]` (`python-pptx>=1.0.2,<2`). Importing TextEngine does not import python-pptx.

## Left unchanged on purpose

- `schema.json` and the browser runtime. Slide parameters are export arguments, not version-3 document fields. Admission still refuses unknown document keys and ignores these parameters because they never enter the document.
- MCP `export_component`. It writes one fresh HTML file under the workspace digest guard. Slide export also writes a `.pptx`, a sibling manifest, and may read a picture path outside that workspace. The `slides` extra is not part of `textengine[agent]`.
- No JavaScript rebuild. No version bump.

## Tests (isolated install)

Python 3.12.3, R 4.3.3, python-pptx 1.0.2, LibreOffice 24.2.7.2. Install:

```text
python3 -m venv /tmp/te-iso
/tmp/te-iso/bin/pip install '.[slides]' pytest mcp==2.3.0 playwright
sudo R CMD INSTALL --library=/usr/local/lib/R/site-library .
export PATH="/tmp/te-iso/bin:$PATH"
export TEXTENGINE_PYTHON=/tmp/te-iso/bin/python3
```

Results:

- `/tmp/te-iso/bin/python -m pytest tests` — 84 passed, 0 failed, 0 skipped
- `Rscript tests/r_contract.R /tmp/te-r-out` — R final contract total 45
- `Rscript tests/r_assets.R /tmp/te-r-out` — R asset checks 26
- `Rscript tests/r_final_closure.R /tmp/te-r-out` — Final closure R checks 19
- `Rscript tests/r_slides.R /tmp/te-r-out` — R slides witness checks 32

The conformance fixture manifest is `slides/1`, engine TextEngine 2.2.0, executor python, component `doc`, editability `mixed` because the caller PNG for KaTeX is the only fallback picture. Numeric block: exact_values 2, signed_zero 1, missing 0, workbook_exact null, values ignored. Object names use `TextEngine:doc:<node type>:<node id>`. Metric runs are the exact strings `1.0000000000000002` and `-0`.

LibreOffice 24.2.7.2 re-save (not Microsoft PowerPoint):

- Shape names, real bullets, the long decimal, and the text `-0` survived.
- LibreOffice reassigned `cNvPr` ids. That is a target-application difference. The file we write matches the manifest ids.
- LibreOffice removed `/customXml/item1.xml`.
- `pdftoppm` produced one PNG of the Impress PDF. That is a LibreOffice render, not a design acceptance.
- python-pptx changed the second run of `TextEngine:doc:paragraph:p` from `Beta` to `Beta-pptx`. After an Impress re-save the paragraph read `Alpha Beta-pptx`. This is not a target-application edit.
- LibreOffice UNO selected that same run and stored `Beta-uno`. Reopening with python-pptx showed runs `Alpha ` and `Beta-uno`. This is the target-application edit.
- TextEngine has no chart, table, or diagram, so those three edits are not objects in this repository.

## What is next

ReportIntelligence composes this manifest. It should call `AddToSlide` or `Export(format="pptx")` on the installed package. Do not reimplement the DrawingML in ReportIntelligence.

Microsoft PowerPoint was not available on this machine. Do not claim PowerPoint acceptance.

If `main` has moved, rebase only this branch, rerun the commands above, then fast-forward. If a fast-forward is still impossible after two attempts, leave this branch pushed and stop.

## Reproduce

```text
git fetch origin main
git checkout grok/ri90-textengine-slides
python3 -m venv /tmp/te-iso
/tmp/te-iso/bin/pip install '.[slides]' pytest mcp==2.3.0 playwright
export PATH="/tmp/te-iso/bin:$PATH"
export TEXTENGINE_PYTHON=/tmp/te-iso/bin/python3
/tmp/te-iso/bin/python -m pytest tests
Rscript tests/r_contract.R /tmp/te-r
Rscript tests/r_assets.R /tmp/te-r
Rscript tests/r_final_closure.R /tmp/te-r
Rscript tests/r_slides.R /tmp/te-r
```
