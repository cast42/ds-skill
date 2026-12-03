# Data Science Skill for Codex

`$data-science` helps you set up and maintain reproducible Python analysis projects. It captures the workflow used in the Leuven F29 cycling analysis and the electric-truck studies, from registering inputs to fitting models and rebuilding publications.

## Install

```sh
git clone https://github.com/cast42/ds-skill.git
mkdir -p ~/.codex/skills
cp -R ds-skill/data-science ~/.codex/skills/
```

In a Codex chat for your analysis project, invoke `$data-science` and describe what you want to build. For example:

> Use `$data-science` to register the supplied CSV, build an offline dataset from the registered snapshot, and generate an HTML report. Show how to trace one reported value to its source rows.

## What it covers

- Start new projects from [cast42/python-minimal-boilerplate](https://github.com/cast42/python-minimal-boilerplate) with `uv`, a pinned Python version, and a lockfile. Extend existing projects using their own layout and commands.
- Preserve raw input snapshots, register the exact versions used, and trace derived values back to source rows, cells, or pages. [Data registration and lineage](data-science/references/lineage.md)
- Use separate Just recipes for refreshing data, building from archived inputs, fitting models, forecasting, and rendering. The suggested names for new projects are `just data-update`, `just data-build`, `just fit`, `just forecast`, and `just report`. [Workflow guide](data-science/references/workflow.md)
- Render HTML or LaTeX from the same saved results with the included Jinja templates. [Publication starter](data-science/assets/publication/)

The skill instructions start in [SKILL.md](data-science/SKILL.md).
