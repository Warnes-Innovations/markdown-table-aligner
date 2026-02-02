#!/usr/bin/env python3
"""
Markdown Table Alignment Module

This module provides utilities for aligning markdown tables by padding
columns to uniform widths, making tables more readable and consistent.

The module calculates the maximum content width for each column (excluding
divider rows) and then pads all cells including divider rows to match
those widths.

Example:
    >>> table = '''
    ... | Name | Age | City |
    ... |---|---|---|
    ... | Alice | 30 | New York |
    ... | Bob | 25 | LA |
    ... '''
    >>> print(align_markdown_table(table))
    | Name  | Age | City     |
    |-------|-----|----------|
    | Alice | 30  | New York |
    | Bob   | 25  | LA       |
"""

import re
from typing import List, Tuple


def is_divider_row(row: str) -> bool:
    """
    Check if a markdown table row is a divider row.
    
    A divider row contains only pipes, dashes, colons, and whitespace.
    Examples: |---|---|, |:---|---:|, | --- | --- |
    
    Args:
        row: A string representing a table row
        
    Returns:
        True if the row is a divider row, False otherwise
        
    Examples:
        >>> is_divider_row("|---|---|")
        True
        >>> is_divider_row("| Name | Age |")
        False
        >>> is_divider_row("|:---|---:|")
        True
    """
    # Remove leading/trailing whitespace
    row = row.strip()
    
    # Check if row contains only valid divider characters
    # Valid characters: pipe (|), dash (-), colon (:), and whitespace
    if not row:
        return False
    
    # Remove all valid divider characters and check if anything remains
    cleaned = re.sub(r'[\|\-:\s]', '', row)
    return len(cleaned) == 0 and '|' in row and '-' in row


def parse_table_row(row: str) -> List[str]:
    """
    Parse a markdown table row into individual cells.
    
    Splits the row by pipe characters and strips whitespace from each cell.
    Handles leading and trailing pipes.
    
    Args:
        row: A string representing a table row
        
    Returns:
        List of cell contents as strings
        
    Examples:
        >>> parse_table_row("| Name | Age | City |")
        ['Name', 'Age', 'City']
        >>> parse_table_row("|---|---|---|")
        ['---', '---', '---']
    """
    # Remove leading and trailing whitespace
    row = row.strip()
    
    # Split by pipe
    parts = row.split('|')
    
    # Remove first and last elements if they're empty (from leading/trailing pipes)
    if parts and parts[0].strip() == '':
        parts = parts[1:]
    if parts and parts[-1].strip() == '':
        parts = parts[:-1]
    
    # Strip whitespace from each cell
    cells = [cell.strip() for cell in parts]
    
    return cells


def calculate_column_widths(rows: List[str]) -> List[int]:
    """
    Calculate the maximum width needed for each column.
    
    Excludes divider rows from width calculation, but ensures all content
    rows are considered. If there are no content rows (only dividers),
    sets minimum width of 3.
    
    Args:
        rows: List of table row strings
        
    Returns:
        List of integers representing the maximum width for each column
        
    Examples:
        >>> rows = ["| Name | Age |", "|---|---|", "| Alice | 30 |"]
        >>> calculate_column_widths(rows)
        [5, 3]
    """
    max_widths = []
    has_content_rows = False
    
    # First pass: determine the number of columns and initialize widths
    for row in rows:
        if not row.strip():
            continue
        cells = parse_table_row(row)
        if len(cells) > len(max_widths):
            max_widths.extend([0] * (len(cells) - len(max_widths)))
    
    # Second pass: calculate maximum widths (excluding divider rows)
    for row in rows:
        row = row.strip()
        if not row:
            continue
            
        if is_divider_row(row):
            continue
        
        has_content_rows = True
        cells = parse_table_row(row)
        for i, cell in enumerate(cells):
            if i < len(max_widths):
                max_widths[i] = max(max_widths[i], len(cell))
    
    # If there are no content rows (only divider rows), set minimum width
    if not has_content_rows:
        max_widths = [max(w, 3) for w in max_widths]
    
    return max_widths


def pad_divider_cell(cell: str, width: int) -> str:
    """
    Pad a divider cell to the specified width.
    
    Preserves alignment indicators (leading/trailing colons) and pads
    with dashes to reach the target width.
    
    Args:
        cell: The divider cell content (e.g., "---", ":---", "---:")
        width: Target width for the cell
        
    Returns:
        Padded divider cell
        
    Examples:
        >>> pad_divider_cell("---", 5)
        '-----'
        >>> pad_divider_cell(":---", 6)
        ':-----'
        >>> pad_divider_cell("---:", 6)
        '-----:'
        >>> pad_divider_cell(":---:", 7)
        ':-----:'
    """
    cell = cell.strip()
    
    # Check for alignment indicators
    left_align = cell.startswith(':')
    right_align = cell.endswith(':')
    
    if left_align and right_align:
        # Center alignment - need to preserve both colons
        total_dashes = width - 2  # Subtract 2 for the colons
        result = ':' + '-' * max(1, total_dashes) + ':'
    elif left_align:
        # Left alignment
        total_dashes = width - 1  # Subtract 1 for the leading colon
        result = ':' + '-' * max(1, total_dashes)
    elif right_align:
        # Right alignment
        total_dashes = width - 1  # Subtract 1 for the trailing colon
        result = '-' * max(1, total_dashes) + ':'
    else:
        # No alignment specified - just fill with dashes
        result = '-' * width
    
    return result


def pad_cell(cell: str, width: int) -> str:
    """
    Pad a regular (non-divider) cell to the specified width.
    
    Pads with spaces on the right to reach the target width.
    
    Args:
        cell: The cell content
        width: Target width for the cell
        
    Returns:
        Padded cell content
        
    Examples:
        >>> pad_cell("Name", 10)
        'Name      '
        >>> pad_cell("Age", 5)
        'Age  '
    """
    return cell.ljust(width)


def align_markdown_table(table: str) -> str:
    """
    Align a markdown table by padding all columns to uniform widths.
    
    This is the main function that takes a markdown table as input and
    returns an aligned version where all columns have consistent widths.
    
    The function:
    1. Parses the table into rows
    2. Calculates maximum width for each column (excluding divider rows)
    3. Pads all cells (including divider rows) to match those widths
    
    Args:
        table: A markdown table as a string
        
    Returns:
        Aligned markdown table as a string
        
    Examples:
        >>> table = '''| Name | Age | City |
        ... |---|---|---|
        ... | Alice | 30 | New York |
        ... | Bob | 25 | LA |'''
        >>> print(align_markdown_table(table))
        | Name  | Age | City     |
        |-------|-----|----------|
        | Alice | 30  | New York |
        | Bob   | 25  | LA       |
        
        >>> table = "| A | B |\\n|:---|---:|\\n| 1 | 2 |"
        >>> print(align_markdown_table(table))
        | A | B |
        |:--|--:|
        | 1 | 2 |
    """
    # Split table into rows
    rows = table.strip().split('\n')
    
    # Filter out empty rows
    rows = [row for row in rows if row.strip()]
    
    if not rows:
        return ""
    
    # Calculate column widths
    widths = calculate_column_widths(rows)
    
    if not widths:
        return table
    
    # Align each row
    aligned_rows = []
    for row in rows:
        row = row.strip()
        cells = parse_table_row(row)
        
        # Pad cells according to calculated widths
        if is_divider_row(row):
            # For divider rows, add 2 to width to account for spaces around pipes in other rows
            # This makes divider rows span the full column width including padding
            padded_cells = [
                pad_divider_cell(cells[i] if i < len(cells) else '---', widths[i] + 2)
                for i in range(len(widths))
            ]
            # Divider rows don't have spaces around pipes
            aligned_row = '|' + '|'.join(padded_cells) + '|'
        else:
            # For regular rows, pad with spaces
            padded_cells = [
                pad_cell(cells[i] if i < len(cells) else '', widths[i])
                for i in range(len(widths))
            ]
            # Regular rows have spaces around pipes
            aligned_row = '| ' + ' | '.join(padded_cells) + ' |'
        
        aligned_rows.append(aligned_row)
    
    return '\n'.join(aligned_rows)


def main():
    """
    Command-line interface for the markdown table aligner.
    
    Reads a markdown table from stdin and outputs the aligned version to stdout.
    """
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] in ['-h', '--help']:
        print(__doc__)
        print("\nUsage: python align_markdown_table.py < input.md > output.md")
        print("   or: echo '| A | B |' | python align_markdown_table.py")
        return
    
    # Read from stdin
    table = sys.stdin.read()
    
    # Align and output
    aligned = align_markdown_table(table)
    print(aligned)


if __name__ == '__main__':
    main()
