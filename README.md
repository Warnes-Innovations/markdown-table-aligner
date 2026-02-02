# Markdown Table Alignment Tool

A standalone Python package for aligning markdown table columns to uniform widths, making tables more readable and consistent.

## Features

- Automatically calculates the maximum content width for each column
- Pads all cells to consistent widths
- Preserves alignment indicators (`:---`, `---:`, `:---:`)
- Handles empty cells gracefully
- Supports tables with varying column counts
- Works with Unicode characters

## Installation

### Install from Source

You can install the package using pip:

```bash
# From the inst/python directory
pip install .

# Or in development/editable mode
pip install -e .
```

### Install from GitHub

```bash
pip install git+https://github.com/brianrathbone/fccData.git#subdirectory=inst/python
```

### Requirements

- Python 3.6 or higher
- No external dependencies

## Usage

### After Installation

Once installed, you can use the command-line tool directly:

```bash
# Align a table from a file
align-markdown-table < table.md > aligned_table.md

# Or use with pipes
cat table.md | align-markdown-table > aligned_table.md
```

### As a Python Module

```python
from markdown_table_aligner import align_markdown_table

# Define your unaligned markdown table
table = """| Name | Age | City |
|---|---|---|
| Alice | 30 | New York |
| Bob | 25 | LA |"""

# Align the table
aligned = align_markdown_table(table)
print(aligned)
```

Output:
```
| Name  | Age | City     |
|-------|-----|----------|
| Alice | 30  | New York |
| Bob   | 25  | LA       |
```

### Without Installation (Direct Script Usage)

If you haven't installed the package, you can still use it directly:

```bash
# From the inst/python directory
python3 -m markdown_table_aligner.aligner < table.md > aligned_table.md

# Or using the standalone script
python3 align_markdown_table.py < table.md > aligned_table.md
```

## Examples

### Basic Table

Input:
```markdown
|Name|Age|City|
|---|---|---|
|Alice|30|New York|
|Bob|25|LA|
```

Output:
```markdown
| Name  | Age | City     |
|-------|-----|----------|
| Alice | 30  | New York |
| Bob   | 25  | LA       |
```

### Table with Alignment Indicators

Input:
```markdown
| Name | Score | Status |
|:---|---:|:---:|
| Alice | 95 | Pass |
| Bob | 72 | Pass |
```

Output:
```markdown
| Name  | Score | Status |
|:------|------:|:------:|
| Alice | 95    | Pass   |
| Bob   | 72    | Pass   |
```

### Table with Empty Cells

Input:
```markdown
| Name | Age | Notes |
|---|---|---|
| Alice | | Important |
| Bob | 25 | |
```

Output:
```markdown
| Name  | Age | Notes     |
|-------|-----|-----------|
| Alice |     | Important |
| Bob   | 25  |           |
```

### Table with Varying Content Lengths

Input:
```markdown
| Short | Medium Length | Very Long Content Here |
|---|---|---|
| A | B | C |
```

Output:
```markdown
| Short | Medium Length | Very Long Content Here |
|-------|---------------|------------------------|
| A     | B             | C                      |
```

## API Reference

### `align_markdown_table(table: str) -> str`

Main function that aligns a markdown table.

**Parameters:**
- `table` (str): A markdown table as a string

**Returns:**
- str: The aligned markdown table

### Helper Functions

The module also exports several helper functions that can be used independently:

- `is_divider_row(row: str) -> bool` - Check if a row is a divider row
- `parse_table_row(row: str) -> List[str]` - Parse a row into cells
- `calculate_column_widths(rows: List[str]) -> List[int]` - Calculate maximum widths
- `pad_divider_cell(cell: str, width: int) -> str` - Pad a divider cell
- `pad_cell(cell: str, width: int) -> str` - Pad a regular cell

## How It Works

1. **Parse the table**: Split the input into rows and identify divider rows
2. **Calculate widths**: Determine the maximum content width for each column, excluding divider rows
3. **Pad cells**: 
   - Regular cells are padded with spaces on the right
   - Divider cells are padded with dashes, preserving alignment indicators
4. **Reconstruct**: Build the aligned table with consistent column widths

## Testing

Run the comprehensive test suite:

```bash
python3 test_align_markdown_table.py
```

Or with pytest:

```bash
python3 -m pytest test_align_markdown_table.py -v
```

The module includes 36 unit tests covering:
- Basic table alignment
- Alignment indicators (left, right, center)
- Empty cells
- Edge cases (single row, only dividers, etc.)
- Unicode characters
- Varying column counts

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

Part of the fccData project.

## Contributing

When contributing, ensure all tests pass and add tests for any new functionality.
