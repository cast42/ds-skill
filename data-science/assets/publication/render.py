"""Render a shared report model as HTML, LaTeX, or both."""

import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

TEMPLATES = Path(__file__).with_name("templates")
OUTPUTS = {"html": "report.html", "tex": "paper.tex"}
TEX_ESCAPES = str.maketrans(
    {
        "\\": r"\textbackslash{}",
        "{": r"\{",
        "}": r"\}",
        "#": r"\#",
        "$": r"\$",
        "%": r"\%",
        "&": r"\&",
        "_": r"\_",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
)


def escape_tex(value):
    """Convert a plain-text field to LaTeX text."""
    return str(value).translate(TEX_ESCAPES)


def render(model, output_format):
    environment = Environment(
        loader=FileSystemLoader(TEMPLATES),
        undefined=StrictUndefined,
        autoescape=output_format == "html",
        variable_start_string="<<" if output_format == "tex" else "{{",
        variable_end_string=">>" if output_format == "tex" else "}}",
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    environment.filters["tex"] = escape_tex
    return environment.get_template(OUTPUTS[output_format]).render(**model)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report_model", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--format", choices=("html", "tex", "both"), default="html")
    args = parser.parse_args()

    model = json.loads(args.report_model.read_text(encoding="utf-8"))
    formats = OUTPUTS if args.format == "both" else (args.format,)
    rendered = {OUTPUTS[fmt]: render(model, fmt) for fmt in formats}

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, document in rendered.items():
        (args.output_dir / filename).write_text(document, encoding="utf-8")


if __name__ == "__main__":
    main()
