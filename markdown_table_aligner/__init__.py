"""
Markdown Table Aligner - A utility for aligning markdown table columns.

This package provides utilities for aligning markdown tables by padding
columns to uniform widths, making tables more readable and consistent.
"""

from .aligner import (
    align_markdown_table,
    is_divider_row,
    parse_table_row,
    calculate_column_widths,
    pad_divider_cell,
    pad_cell,
)

__version__ = "0.1.0"
__all__ = [
    "align_markdown_table",
    "is_divider_row",
    "parse_table_row",
    "calculate_column_widths",
    "pad_divider_cell",
    "pad_cell",
]
