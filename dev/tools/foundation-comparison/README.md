# Focused foundation trial

Run npm ci, node build.mjs, copy index.html and fixture.html to public, and serve
public on loopback. Select ?editor=tiptap, ?editor=lexical or ?editor=blocknote.
Use the same fixture, physically type, insert a programmatic note, Save, then
Reopen. window.candidate.get() returns native structured state; export() returns
the configured adapter's HTML (BlockNote explicitly uses its lossy HTML export).
Rich import support is measured only for these minimally configured adapters.

No packages here are production runtime dependencies. This directory is a development prototype only.
