"""Differ module.

This module is inspired by difflib.Differ which creates human readable diff
output. Instead of text it outputs html which can be displayed by diff popup
well.
"""
import difflib
import html


def highlight_diff(old_lines, new_lines):
    """Generate the html string with highlighted diff."""
    pass






def _fancy_replace(a, alo, ahi, b, blo, bhi):
    """Generate comparison results for a same-tagged range."""
    pass




def _dump_lines(tag, x, lo, hi):
    """Generate comparison results for a same-tagged range."""
    pass


def _dump_line(tag, x):
    """Generate comparison results for a same-tagged range."""
    pass


def _dump_chunk(tag, x):
    """Generate comparison results for a same-tagged range."""
    pass


