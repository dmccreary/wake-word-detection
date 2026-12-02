"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical (see README.md).
MkDocs renders it differently -- most visibly it does not rewrite relative
<iframe src> paths, so a MicroSim or dashboard embedded from a top-level
(non-index.md) page would show up as a broken frame. This book's one
existing iframe embed (docs/dashboards/wake-word-explorer/index.md) lives in
its own directory, so it isn't affected today, but any future top-level
MicroSim page would be.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs renders it differently: it does not rewrite relative <iframe src> "
    "paths, so a MicroSim or dashboard embedded from a top-level page would "
    "appear as a broken frame in this preview.\n"
    "Use `zensical serve` from the `zensical` conda env instead (see "
    "README.md)."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
