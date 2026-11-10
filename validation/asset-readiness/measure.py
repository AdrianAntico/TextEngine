"""Cold and warm load of a scientific note and the full font set.

Writes one JSON object to stdout. Evidence files stay in the temporary directory.
"""
import json, statistics, sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from tempfile import TemporaryDirectory
import textengine as te
from playwright.sync_api import sync_playwright

NOTE = te.Text(
    te.Heading("Annual mean", id="h"),
    te.Paragraph([te.Span("Supplied CO"), te.Span("2", subscript=True), te.Span(" remains an exact observation.")], id="p"),
    te.Metric("2024 / NOAA GML", "422.79", unit="ppm", uncertainty="Supplied uncertainty: 0.09 ppm", source="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt", id="m"),
    te.Metric("Signed zero", "-0", id="z"),
    te.Equation(r"C_{CO_2}=422.79+\frac{\alpha}{2}", id="eq"),
    EditorParams=te.EditorParams(editable=True),
    id="note", title="Scientific note")
FULL = te.Text(
    te.Heading("Full typographic set", id="h"),
    te.Paragraph("Every bundled mathematics family is required.", id="p"),
    te.Equation(r"\mathscr{L}+\mathfrak{g}+\mathcal{F}+\mathbb{R}+\mathsf{A}+\mathtt{k}+\sum_{i=1}^{n}\left(\frac{\alpha}{2}\right)", id="eq"),
    EditorParams=te.EditorParams(editable=True),
    id="full", title="Full typography")

CASES = (
    ("note-document-woff2", NOTE, te.AssetParams(fonts="document", formats="woff2")),
    ("note-document-all-formats", NOTE, te.AssetParams(fonts="document", formats="all")),
    ("full-document-all-formats", FULL, te.AssetParams(fonts="document", formats="all")),
    ("full-fonts-woff2", FULL, te.AssetParams(fonts="full", formats="woff2")),
)

PROBE = """() => {
  const nav = performance.getEntriesByType('navigation')[0];
  const mark = performance.getEntriesByName('te-ready').at(-1);
  const style = document.querySelector('[data-textengine-assets="style"]');
  const runtime = document.querySelector('[data-textengine-assets="runtime"]');
  return {
    transfer: nav.transferSize,
    encoded: nav.encodedBodySize,
    decoded: nav.decodedBodySize,
    loadMs: nav.loadEventEnd,
    readyMs: mark ? mark.startTime : null,
    heap: performance.memory ? performance.memory.usedJSHeapSize : null,
    families: style?.getAttribute('data-textengine-font-families'),
    formats: style?.getAttribute('data-textengine-font-formats'),
    styleBytes: style ? new TextEncoder().encode(style.textContent).length : 0,
    runtimeBytes: runtime ? new TextEncoder().encode(runtime.textContent).length : 0,
    ready: document.querySelector('[data-te-mount]')?.textEngine?.ready === true,
    acceptsInput: document.querySelector('[data-te-mount]')?.textEngine?.acceptsInput === true
  };
}"""

def html_for(component, params):
    body = str(te.Render(component, AssetParams=params))
    return "<!doctype html><meta charset=\"utf-8\"><script>document.addEventListener('textengine:ready',()=>performance.mark('te-ready'),true);</script>"+body

def median(rows, key):
    values = [row[key] for row in rows if row[key] is not None]
    return statistics.median(values) if values else None

def main():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        payloads = {}
        for name, component, params in CASES:
            text = html_for(component, params)
            (root / (name+".html")).write_text(text, encoding="utf-8")
            payloads[name] = len(text.encode())
        class Handler(SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=str(root), **kwargs)
            def log_message(self, format, *args):
                return
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        import threading
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        report = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel="chrome", headless=True, args=["--enable-precise-memory-info"])
            for name, _, _ in CASES:
                url = f"http://127.0.0.1:{port}/{name}.html"
                cold, warm = [], []
                for _ in range(3):
                    context = browser.new_context()
                    page = context.new_page()
                    page.goto(url, wait_until="load")
                    page.wait_for_function("() => document.querySelector('[data-te-mount]')?.textEngine?.ready===true")
                    cold.append(page.evaluate(PROBE))
                    page.reload(wait_until="load")
                    page.wait_for_function("() => document.querySelector('[data-te-mount]')?.textEngine?.ready===true")
                    warm.append(page.evaluate(PROBE))
                    context.close()
                sample = cold[0]
                report.append({
                    "case": name,
                    "payloadBytes": payloads[name],
                    "styleBytes": sample["styleBytes"],
                    "runtimeBytes": sample["runtimeBytes"],
                    "families": sample["families"],
                    "formats": sample["formats"],
                    "cold": {"transferBytes": median(cold, "transfer"), "encodedBytes": median(cold, "encoded"), "loadMs": round(median(cold, "loadMs"), 2), "readyMs": round(median(cold, "readyMs"), 2), "heapBytes": int(median(cold, "heap"))},
                    "warm": {"transferBytes": median(warm, "transfer"), "encodedBytes": median(warm, "encoded"), "loadMs": round(median(warm, "loadMs"), 2), "readyMs": round(median(warm, "readyMs"), 2), "heapBytes": int(median(warm, "heap"))},
                    "readyAndEditable": sample["ready"] and sample["acceptsInput"],
                })
            browser.close()
        server.shutdown()
    json.dump({"iterations": 3, "summary": "median of three cold contexts and their reloads", "cases": report}, sys.stdout, indent=2)
    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
