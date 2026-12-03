# Just, modeling, and publications

## Just recipes

Put orchestration in the `justfile` and transformation logic in scripts or modules. Add recipes for the stages the project actually uses. This example assumes the project implements the indicated scripts and uses a registered local input snapshot for builds.

```just
# Fetch and register fresh snapshots.
data-update:
    uv run --locked python scripts/update_data.py

# Validate and build from a pinned, available snapshot.
data-build:
    uv run --locked python scripts/build_data.py

# Fit from built inputs and versioned configuration.
fit:
    uv run --locked python scripts/fit.py

# Score or forecast from a compatible saved fit.
forecast:
    uv run --locked python scripts/forecast.py

# Build a report from saved results.
report:
    uv run --locked python scripts/build_report.py
```

Document first-run prerequisites and the exact offline order (`just data-build`, then `just fit`, `just forecast`, and `just report` for this example). A convenience recipe can compose those steps. Make missing inputs actionable by naming the recipe or approved import that produces them. A report-only run should be able to consume saved results from a prior build. A status or plan recipe helps when the project chooses between reusing results and triggering a costly refit.

## Fit and forecast

- Keep the model version, assumptions, splits, and applicable random seeds in tracked configuration. Give fits an output directory or run ID. Save parameters or draws, metrics and diagnostics, and run metadata linking the data snapshot and prepared input, code, configuration, and dependency lock. Keep observations, estimated values, and scenario assumptions identifiable in outputs.
- Validate the relevant baseline and holdout or backtest where they exist. Record scenario changes separately from fitted parameters. Reuse a fit for a forecast when its training inputs and fit settings are compatible, and compare scenarios on the same baseline where the analysis calls for it.
- Before using a saved fit, check its required artifacts as well as hashes or run metadata. A missing posterior, coefficient table, or evaluation file can block a build even when the recorded inputs match. Keep prior successful artifacts available if a rerun fails.

## Template-driven publications

Keep authored text and templates in version control. Build tables, figures, uncertainty summaries, and provenance from saved outputs into a shared report model. Feed that model to the requested HTML, LaTeX, or existing Word renderer. Keep units, labels, rounding, and result IDs consistent across formats. For a research paper, build generated tables and figures as part of the publication recipe, then compile the manuscript with the project's TeX engine. Keep generated files in a designated output directory.

For a new project without a publication stack, copy [the starter](../assets/publication/) into `publication/`, add `jinja2` to the project's locked dependencies, and generate `publication/report.json` from authored text and project results. The starter expects this JSON shape (`lang` and each section's `results` are optional).

```json
{
  "lang": "en",
  "title": "Demand forecast",
  "summary": "The forecast uses the December input snapshot.",
  "sections": [
    {
      "heading": "Results",
      "paragraphs": ["The base scenario uses the observed growth rate."],
      "results": [
        {"label": "2027 base demand", "value": "125", "unit": "units", "point_id": "base-2027-demand"}
      ]
    }
  ]
}
```

Call the renderer from a Just recipe after the report model has been assembled. For example, `uv run --locked python publication/render.py publication/report.json reports --format html` writes `reports/report.html`. Use `--format tex` for `reports/paper.tex`, or `--format both` for both. Compile with `tectonic --outdir reports reports/paper.tex` if PDF is requested and the project has no preferred engine. Existing report stacks can use the same shared data model pattern with their own templates and build commands.

Open the rendered HTML or compiled PDF, check links or asset packaging as applicable, and compare a representative table cell or figure value with its traced result and run metadata.
