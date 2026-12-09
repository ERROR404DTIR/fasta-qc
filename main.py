#!/usr/bin/env python3
"""Validate FASTA files and report sequence quality metrics."""
import argparse
import json
import re
import sys
from pathlib import Path

VALID = set("ACGTUNRYKMSWBDHV.-")

def parse_fasta(text):
    records, name, chunks = [], None, []
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(";"):
            continue
        if line.startswith(">"):
            if name is not None:
                records.append((name, "".join(chunks)))
            name, chunks = line[1:].strip(), []
            if not name:
                raise ValueError(f"line {line_no}: empty FASTA header")
        else:
            if name is None:
                raise ValueError(f"line {line_no}: sequence data before first header")
            chunks.append(re.sub(r"\s+", "", line).upper())
    if name is not None:
        records.append((name, "".join(chunks)))
    if not records:
        raise ValueError("no FASTA records found")
    return records

def analyze(records):
    seen, report = set(), []
    for name, seq in records:
        invalid = sorted(set(seq) - VALID)
        gc = sum(c in "GC" for c in seq)
        report.append({"id": name, "length": len(seq), "gc_percent": round(gc * 100 / len(seq), 2) if seq else None,
                       "ambiguous_bases": sum(c not in "ACGT" for c in seq), "invalid_symbols": invalid,
                       "duplicate_id": name in seen, "empty_sequence": not bool(seq)})
        seen.add(name)
    return {"records": report, "record_count": len(report), "total_bases": sum(x["length"] for x in report),
            "valid": all(not x["invalid_symbols"] and not x["duplicate_id"] and not x["empty_sequence"] for x in report)}

def main(argv=None):
    p = argparse.ArgumentParser(description="Inspect FASTA records and report basic sequence quality.")
    p.add_argument("input", type=Path)
    p.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = p.parse_args(argv)
    try:
        result = analyze(parse_fasta(args.input.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"fasta-qc: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Records: {result['record_count']} | Bases: {result['total_bases']} | Valid: {result['valid']}")
        for r in result["records"]:
            print(f"{r['id']}: {r['length']} bp, GC={r['gc_percent']}%, ambiguous={r['ambiguous_bases']}, invalid={','.join(r['invalid_symbols']) or '-'}")
    return 0 if result["valid"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
