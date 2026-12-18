# Termux bridge: legacy Cognitive Filter runtime

## Why the regression import failed

`tests/test_cognitive_filter_regression.py` exercises the legacy runtime module
`skills.py`. That runtime is not part of this repository's current tracked source;
the test expects it under `.audit/extracted/`. The new `iac_core` tests do not replace
those legacy behavior checks.

The test now searches recursively under `.audit/extracted/`. If the legacy module
is absent or ambiguous, the legacy test module is marked **skipped**, not passed.
This makes the difference visible in unittest output while allowing the independent
new-core checks to run.

## Termux steps

From the repository root:

```bash
pkg update
pkg install python git
git pull
python -m unittest discover -s tests -p 'test_core.py' -v
python -m iac_core.cli validate --input examples/records.jsonl --edges examples/edges.jsonl
```

Locate an original project archive you already trust. Do not download an unknown
ZIP or fabricate a replacement module. If the archive is in Downloads, enable
shared-storage access once and inspect the filename:

```bash
termux-setup-storage
ls -lh ~/storage/downloads
```

Prepare the runtime from the actual archive (replace the example path):

```bash
python scripts/prepare_cognitive_filter.py --archive ~/storage/downloads/Shroomy_IAC_updated_2026-11-24.zip
```

Then run the complete suite:

```bash
python -m unittest discover -s tests -v
```

If preparation reports multiple `skills.py` files, stop and identify the correct
version rather than choosing one automatically. If it reports none, the archive
is not the expected runtime package. If the archive has dependencies outside the
ZIP, the import may succeed but runtime tests can still fail; preserve those failures.

## What results mean

- `test_core.py` passing means the new schema/store layer passed its local unit tests.
- Legacy tests passing means the selected extracted `skills.py` passed the listed regression contracts.
- Legacy tests skipped means the old runtime has not been tested; it is **not** a success claim.
- Fixture validation is only a schema check, not a retrieval benchmark or evidence of general reasoning ability.

The preparation script extracts into the ignored local `.audit/extracted/` directory.
The legacy runtime is not committed to Git and is not uploaded by these commands.
