# Built for big jobs

A 400-slide deck took 3.07 seconds. The file was 0.97 MB.

The measured run opens a blank deck and adds one blank slide for each page. AddToSlide writes one heading and one paragraph onto that slide. The deck is saved once. The clock includes building the component. The same machine recorded three runs at each size. The table shows the middle run.

| Slides | Seconds | File, MB |
|---:|---:|---:|
| 10 | 0.05 | 0.05 |
| 100 | 0.53 | 0.26 |
| 400 | 3.07 | 0.97 |

The program is [deck_benchmark.py](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck_benchmark.py). The host, the three runs, and the byte counts are in [deck-results.json](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck-results.json).

Measured on Windows-10-10.0.19045-SP0. Python 3.12.6. TextEngine 2.2.0.
