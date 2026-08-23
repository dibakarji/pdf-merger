#!/usr/bin/env python3
"""Merge PDF files, optionally extracting page ranges (file.pdf:1-3)."""

import argparse
import re
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter

RANGE_RE = re.compile(r"^(\d+)?\s*-\s*(\d+)?$")


def parse_pages(spec: str, total: int) -> list[int]:
    """Turn '1-3', '5-', '-2' or '' into a 0-based page index list."""
    if not spec:
        return list(range(total))
    match = RANGE_RE.match(spec.strip())
    if not match:
        raise ValueError(f"Invalid range '{spec}'")
    start = int(match.group(1)) if match.group(1) else 1
    end = int(match.group(2)) if match.group(2) else total
    if start < 1 or end > total or start > end:
        raise ValueError(f"Range {start}-{end} outside document (1-{total})")
    return list(range(start - 1, end))


def main():
    parser = argparse.ArgumentParser(description="Merge PDF files")
    parser.add_argument("inputs", nargs="+",
                        help="PDFs to merge, optionally with :start-end ranges")
    parser.add_argument("-o", "--output", default="merged.pdf",
                        help="Output file (default: merged.pdf)")
    args = parser.parse_args()

    writer = PdfWriter()
    for entry in args.inputs:
        path_str, _, range_spec = entry.rpartition(":") or (entry, "", "")
        if not path_str:
            path_str, range_spec = entry, ""
        src = Path(path_str)

        if not src.is_file():
            sys.exit(f"File not found: {src}")

        try:
            reader = PdfReader(str(src))
            if reader.is_encrypted:
                sys.exit(f"'{src.name}' is password protected - cannot merge.")
            pages = parse_pages(range_spec, len(reader.pages))
            for idx in pages:
                writer.add_page(reader.pages[idx])
            shown = f"{len(pages)} of {len(reader.pages)} pages"
            print(f"Adding {src.name} ({shown})")
        except ValueError as e:
            sys.exit(f"{src.name}: {e}")
        except Exception as e:  # corrupt pdf etc.
            sys.exit(f"Could not read {src.name}: {e}")

    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"\nWrote {args.output} ({len(writer.pages)} pages)")


if __name__ == "__main__":
    main()
