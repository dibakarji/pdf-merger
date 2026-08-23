# PDF Merger 📚

Combine multiple PDFs into one document with optional per-file page ranges. Powered by [pypdf](https://pypi.org/project/pypdf/).

## Features

- Merge any number of PDFs in the order given
- Extract page ranges per file (`file.pdf:1-3`)
- Shorthand ranges (`5-` = page 5 to end)
- Warns clearly about encrypted or corrupt files instead of crashing midway

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python merge_pdfs.py admit_card.pdf photo.pdf signature.pdf -o application.pdf
python merge_pdfs.py book.pdf:1-10 book.pdf:50- -o excerpt.pdf
```

## Example

```
$ python merge_pdfs.py part1.pdf part2.pdf -o combined.pdf
Adding part1.pdf (12 pages)
Adding part2.pdf (8 pages)

Wrote combined.pdf (20 pages)
```

---
Part of my **31 Python Projects** challenge - one small, genuine project at a time.
