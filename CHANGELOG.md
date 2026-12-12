# Changelog

## 2.2.0

R and Python are both version 2.2.0. This version is the current source. It has not been tagged or published to PyPI.

- Structured text in both languages: headings, paragraphs, spans, lists, quotes, equations, code, metrics, citations, and references.
- HTML export uses the bundled editor runtime. KaTeX typesets an expression you supply. lowlight highlights code you supply. Neither one calculates a result.
- Metric values stay decimal text. `-0` and `1.0000000000000002` are not passed through a binary float.
- The Python distribution is `textengine-py`. The import package remains `textengine`.
- PowerPoint placement is optional. It needs Python with `textengine-py[slides]`, including when R starts that interpreter.
- Licensed under the Apache License, Version 2.0. `NOTICE` and `THIRD_PARTY_NOTICES` name the bundled components.
