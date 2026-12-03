# Data registration and lineage

Use the repository's established paths and metadata contract. For a new project, the following layout is enough to reconstruct what was used.

```text
data/
  raw/<source_id>/<sha256>/<original-filename>
  source_register.json
  manifests/<snapshot-id>.json
  processed/lineage.json
  processed/<derived-dataset>
config/<model-or-scenario>.json
```

## Source register and snapshots

- Use a stable `source_id` for a logical source and a SHA-256 digest for its exact retained bytes. Store the publisher, title, source type, landing page, actual download URL or supplied-file reference, retrieval or import time in UTC, relative path or approved storage reference, file size, coverage, and known limitations where applicable.
- Derive the register and the snapshot manifest from actual imports and downloads. Distinguish an original file, a web capture, and a citation with no retained file. Record unavailable metadata as unknown. Record the date of a fresh download as that download's date.
- Validate an incoming file and write it into a new immutable location before updating the active manifest. Keep the old manifest available, even when the provider serves a correction from the same URL. Reuse an existing archived payload when the digest matches. A pinned run records the manifest ID or digest and verifies the archived bytes before transforming them.
- Apply the project's data retention policy before storing or committing payloads. Treat supplied data as local unless tracking or sharing it is authorized. Where payloads are kept outside Git, document the approved way to obtain them. Keep fixtures synthetic or explicitly cleared.

## Derived dataset and point lineage

- For an output, record its relative path and digest, snapshot ID or digest, upstream dataset IDs and hashes, transformation entry point and code revision or digest, configuration or assumption hashes, and the output grain and units. Include material filters, joins, mappings, formulas, and treatment of missing or unresolved values.
- Use a stable result key based on dimensions such as period, geography, scenario, and metric. Keep the snapshot or run ID alongside the key so the same key can be traced in two builds. Store or generate point-level references with the precision the calculation needs, such as worksheet and cell, original row key or physical row number, PDF page and table, or query and selection over a pinned extract.
- Expose a trace command or query for reported points. It should show the upstream inputs and rules, reconstruct a representative value, and show numerator, denominator, or weights where applicable. When OCR or manual transcription is used, retain the original value or source location and tie each correction to the source version that justified it.
- Match validation to the calculation. Check grain and duplicates before joining, coverage before comparing periods, and units and denominators before interpreting rates. Reconcile a representative aggregate with the pinned input rows and record coverage gaps or proxies in the output metadata.
