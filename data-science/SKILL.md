---
name: data-science
description: Set up or extend reproducible Python data science projects using the cast42 boilerplate, registered source snapshots, traceable datasets, Just recipes for data updates and model fitting, and HTML or LaTeX publications built from saved results. Use for repository-backed analysis, modeling, and publication workflows.
---

# Reproducible data science projects

## Set up the project

- Start a new Python project from [cast42/python-minimal-boilerplate](https://github.com/cast42/python-minimal-boilerplate). Use its `AGENTS.md` and bundled setup skill for project naming and tooling. Use a local copy of the template for local work. Create a GitHub repository only when requested.
- In an existing project, read its instructions, `pyproject.toml`, `justfile`, source register, and build documentation. Extend its existing paths, schemas, and recipes. Keep the project's supported Python version and dependency tooling. In a new project, use `uv`, pin Python, and track `uv.lock` with `pyproject.toml`.
- Use marimo for interactive exploration when a notebook helps. Put production transformations and model code in importable modules or runnable scripts that a clean checkout can execute through Just.

## Register and trace data

- Keep immutable downloads and supplied files under `data/raw/` or the repository's existing source directories. Keep cleaned and derived data under `data/processed/` or `data/derived/`. Separate editable assumptions from both.
- Register the exact source snapshot used in each build. Preserve older snapshots and their manifests when sources are refreshed. Record derived outputs with their input snapshots, transformation code, and rules. Give reported points stable keys and retain enough source coordinates and calculation details to reproduce a representative point.
- Use [Data registration and lineage](references/lineage.md) when adding, updating, or tracing a source or derived dataset.

## Run the workflow through Just

- Give data acquisition, offline data builds, fitting, scenario evaluation, and publication their own recipes when those stages exist. The starter names are `just data-update`, `just data-build`, `just fit`, `just forecast`, and `just report`. Keep the boilerplate's `just update` for dependency updates. Match names already in use in an existing project.
- Make the data build read registered snapshots. Make the fit read built data and versioned assumptions. Make report rendering read saved results. Check that required artifacts exist and match their inputs before reusing them. Provide an explicit offline rebuild path and keep network refreshes and expensive refits visible in the command sequence.
- Use [Just, modeling, and publications](references/workflow.md) for recipe examples, fit and forecast metadata, and the publication starter.

## Verify the requested path

Run the relevant Just recipes from the project root and exercise the documented setup with a clean checkout or isolated output directory when practical. For data changes, trace a representative result back to its source and verify the calculation. For reports, compare representative values against the saved results and inspect the rendered files. Record which source snapshot, assumptions, and fit or scenario produced the delivered outputs.
