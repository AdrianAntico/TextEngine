# Asset selection and editor readiness

Measured on this tree with headless Chrome, three cold browser contexts and a reload of each.
The page is one self-contained HTML file. Transfer bytes are the navigation `transferSize`
(the file plus response headers). Ready time is `performance.mark` at `textengine:ready`.
Heap is `performance.memory.usedJSHeapSize` after that signal. The median of the three runs
is shown. This is a local loopback observation, not a hosted network certification.

The scientific note is a heading, prose, the supplied values `422.79` and `-0`, and
`C_{CO_2}=422.79+\frac{\alpha}{2}`. The full document uses script, fraktur, calligraphic,
blackboard, sans, typewriter, a summation, and a scaled delimiter, so every bundled family
is required.

| Case | Stylesheet | Payload | Cold transfer | Cold ready | Cold heap | Warm transfer | Warm ready |
|---|---:|---:|---:|---:|---:|---:|---:|
| Note, `fonts="document"`, `formats="woff2"` | 182,111 | 1,086,728 | 1,087,028 | 139.2 ms | 6,221,009 | 300 | 43.3 ms |
| Note, `fonts="document"`, `formats="all"` | 677,537 | 1,582,152 | 1,582,452 | 150.6 ms | 6,199,003 | 300 | 51.3 ms |
| Full notation, `fonts="document"`, `formats="all"` | 1,463,735 | 2,367,234 | 2,367,534 | 164.0 ms | 6,210,533 | 300 | 67.8 ms |
| Full families, `fonts="full"`, `formats="woff2"` | 372,863 | 1,276,211 | 1,276,511 | 139.7 ms | 6,220,500 | 300 | 47.8 ms |

`fonts="full"` and `formats="all"` is the complete stylesheet, byte for byte, and is what the
full-notation row embeds. Warm transfer is 300 bytes because the reload was served from cache.
Warm heap in the same renderer was higher after reload (about 11–13 MB) and is not a second
clean process.

The KaTeX pixels for the scientific equation matched between the note's woff2 subset and the
complete stylesheet. Blackboard bold matched when that document selected `KaTeX_AMS`. The same
blackboard equation painted differently on the note's stylesheet, and that page had no loaded
`KaTeX_AMS` face.

## Limits that remain

The runtime script is 899,771 bytes in every row. It still contains the editor, KaTeX, and
highlighting, so a later host-directed equation can be typeset. Removing that script would
remove those features. JavaScript heap stays near 6.2 MB cold for the same reason: the font
files are transfer weight, and the decoded editor is the heap.

`fonts="document"` follows the supplied notation. A later edit that introduces a new alphabet,
such as `\mathbb` on the note above, does not gain that font file until the host loads it.
`fonts="full"` with `formats="woff2"` keeps every family for that case in the verified browser.
`formats="all"` also keeps the woff and truetype copies. The default is that complete set.

`whenReady(element, {acceptsInput: true})` resolves when the view is editable. The engine
tests focus and insert text in that turn, including an immediate mount, a delayed mount, a
destroy-and-replace before the promise settles, a remount, save/reopen, and a read-only
control promoted with `EditorParams`. The inserted characters are present after the browser
delivers the input. A read-only view reports `ready` and `acceptsInput === false`, and the
same insertion does not change its text.
