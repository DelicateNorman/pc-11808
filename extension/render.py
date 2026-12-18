"""Typeset the manuscript with Pandoc and pdfLaTeX."""

import re
from pathlib import Path
from subprocess import run

parts = "statement orbit overlap kneser measurement axis phases transpose period pairs constraints search modular checks".split()
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "../layout.tex",
        "-V",
        "geometry:margin=20mm",
        "-V",
        "papersize:b5",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(
        re.sub(r"\[([^\]]+)\]\(([\w.]+)\)", r"\1", Path(p + ".md").read_text())
        for p in parts
    ),
    text=True,
    check=True,
)
