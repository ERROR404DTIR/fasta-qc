# fasta-qc

![FASTA-QC banner](assets/banner.svg)

A small, offline FASTA validator for sequence files. It catches malformed headers, data before the first record, duplicate identifiers, empty sequences and symbols outside the accepted IUPAC DNA/RNA alphabet. It also reports sequence length, GC percentage and ambiguous-base counts.

## Run

Requires Python 3.9+; no third-party packages.

```bash
python3 main.py sequences.fasta
python3 main.py sequences.fasta --json
```

Exit codes: `0` valid input, `1` records were parsed but quality checks failed, `2` file or FASTA parsing error.

## Checks and interpretation

- Accepts multiline records and ignores blank lines and `;` comments.
- Uses the IUPAC ambiguity symbols `N R Y K M S W B D H V` plus `U`, `.` and `-`.
- GC percentage is calculated from G and C bases over the full sequence length. Ambiguous symbols are included in the denominator; empty sequences report `null`.
- This is a lightweight format/quality screen, not a biological validation or contamination analysis.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Layout

```text
main.py
 tests/test_main.py
 assets/banner.svg
```

## Contributing

Please include a focused test for each new validation rule and keep the default runtime dependency-free.

## License

MIT. See [LICENSE](LICENSE).
