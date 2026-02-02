#!/usr/bin/env python3
"""
Unit tests for the markdown table alignment module.

Run with: python -m pytest test_align_markdown_table.py
or: python test_align_markdown_table.py
"""

import unittest
import sys
from pathlib import Path

# Try importing from the installed package first, fall back to local import
try:
    from markdown_table_aligner import (
        is_divider_row,
        parse_table_row,
        calculate_column_widths,
        pad_divider_cell,
        pad_cell,
        align_markdown_table
    )
except ImportError:
    # Fall back to local import for backwards compatibility
    sys.path.insert(0, str(Path(__file__).parent))
    from align_markdown_table import (
        is_divider_row,
        parse_table_row,
        calculate_column_widths,
        pad_divider_cell,
        pad_cell,
        align_markdown_table
    )


class TestIsDividerRow(unittest.TestCase):
    """Test cases for the is_divider_row function."""
    
    def test_simple_divider(self):
        """Test simple divider row detection."""
        self.assertTrue(is_divider_row("|---|---|"))
        self.assertTrue(is_divider_row("| --- | --- |"))
        self.assertTrue(is_divider_row("|-----|-----|"))
    
    def test_aligned_dividers(self):
        """Test divider rows with alignment indicators."""
        self.assertTrue(is_divider_row("|:---|---|"))
        self.assertTrue(is_divider_row("|---:|---|"))
        self.assertTrue(is_divider_row("|:---:|:---:|"))
        self.assertTrue(is_divider_row("| :--- | ---: | :---: |"))
    
    def test_non_divider_rows(self):
        """Test that regular content rows are not detected as dividers."""
        self.assertFalse(is_divider_row("| Name | Age |"))
        self.assertFalse(is_divider_row("| Alice | 30 |"))
        self.assertFalse(is_divider_row("| - | test |"))
    
    def test_empty_row(self):
        """Test empty row handling."""
        self.assertFalse(is_divider_row(""))
        self.assertFalse(is_divider_row("   "))


class TestParseTableRow(unittest.TestCase):
    """Test cases for the parse_table_row function."""
    
    def test_simple_row(self):
        """Test parsing a simple row."""
        cells = parse_table_row("| Name | Age | City |")
        self.assertEqual(cells, ['Name', 'Age', 'City'])
    
    def test_divider_row(self):
        """Test parsing a divider row."""
        cells = parse_table_row("|---|---|---|")
        self.assertEqual(cells, ['---', '---', '---'])
    
    def test_row_with_varying_whitespace(self):
        """Test parsing rows with different amounts of whitespace."""
        cells = parse_table_row("|  Name  |Age|  City  |")
        self.assertEqual(cells, ['Name', 'Age', 'City'])
    
    def test_row_with_empty_cells(self):
        """Test parsing rows with empty cells."""
        cells = parse_table_row("| Name | | City |")
        self.assertEqual(cells, ['Name', '', 'City'])
    
    def test_aligned_divider(self):
        """Test parsing divider with alignment indicators."""
        cells = parse_table_row("|:---|---:|")
        self.assertEqual(cells, [':---', '---:'])


class TestCalculateColumnWidths(unittest.TestCase):
    """Test cases for the calculate_column_widths function."""
    
    def test_simple_table(self):
        """Test width calculation for a simple table."""
        rows = [
            "| Name | Age |",
            "|---|---|",
            "| Alice | 30 |"
        ]
        widths = calculate_column_widths(rows)
        self.assertEqual(widths, [5, 3])
    
    def test_varying_widths(self):
        """Test width calculation with varying content widths."""
        rows = [
            "| Name | Age | City |",
            "|---|---|---|",
            "| Alice | 30 | New York |",
            "| Bob | 25 | LA |"
        ]
        widths = calculate_column_widths(rows)
        self.assertEqual(widths, [5, 3, 8])
    
    def test_excludes_divider_from_width(self):
        """Test that divider rows don't affect width calculation."""
        rows = [
            "| A | B |",
            "|-------|-------|",
            "| 1 | 2 |"
        ]
        widths = calculate_column_widths(rows)
        # Width should be based on content, not divider dashes
        self.assertEqual(widths, [1, 1])
    
    def test_empty_cells(self):
        """Test width calculation with empty cells."""
        rows = [
            "| Name | Age | City |",
            "|---|---|---|",
            "| Alice | | New York |"
        ]
        widths = calculate_column_widths(rows)
        self.assertEqual(widths, [5, 3, 8])
    
    def test_single_row(self):
        """Test width calculation with single row."""
        rows = ["| Name | Age |"]
        widths = calculate_column_widths(rows)
        self.assertEqual(widths, [4, 3])


class TestPadDividerCell(unittest.TestCase):
    """Test cases for the pad_divider_cell function."""
    
    def test_simple_divider(self):
        """Test padding a simple divider."""
        result = pad_divider_cell("---", 5)
        self.assertEqual(result, "-----")
    
    def test_left_aligned_divider(self):
        """Test padding a left-aligned divider."""
        result = pad_divider_cell(":---", 6)
        self.assertEqual(result, ":-----")
    
    def test_right_aligned_divider(self):
        """Test padding a right-aligned divider."""
        result = pad_divider_cell("---:", 6)
        self.assertEqual(result, "-----:")
    
    def test_center_aligned_divider(self):
        """Test padding a center-aligned divider."""
        result = pad_divider_cell(":---:", 7)
        self.assertEqual(result, ":-----:")
    
    def test_minimum_width(self):
        """Test padding with minimum width."""
        result = pad_divider_cell("---", 3)
        self.assertEqual(result, "---")


class TestPadCell(unittest.TestCase):
    """Test cases for the pad_cell function."""
    
    def test_simple_padding(self):
        """Test simple cell padding."""
        result = pad_cell("Name", 10)
        self.assertEqual(result, "Name      ")
        self.assertEqual(len(result), 10)
    
    def test_no_padding_needed(self):
        """Test when cell is already at target width."""
        result = pad_cell("Name", 4)
        self.assertEqual(result, "Name")
    
    def test_empty_cell(self):
        """Test padding an empty cell."""
        result = pad_cell("", 5)
        self.assertEqual(result, "     ")
        self.assertEqual(len(result), 5)


class TestAlignMarkdownTable(unittest.TestCase):
    """Test cases for the align_markdown_table function."""
    
    def test_simple_table(self):
        """Test aligning a simple table."""
        table = """| Name | Age | City |
|---|---|---|
| Alice | 30 | New York |
| Bob | 25 | LA |"""
        
        expected = """| Name  | Age | City     |
|-------|-----|----------|
| Alice | 30  | New York |
| Bob   | 25  | LA       |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_table_with_alignment(self):
        """Test aligning a table with column alignment indicators."""
        table = """| Name | Age | City |
|:---|---:|:---:|
| Alice | 30 | NYC |
| Bob | 25 | LA |"""
        
        expected = """| Name  | Age | City |
|:------|----:|:----:|
| Alice | 30  | NYC  |
| Bob   | 25  | LA   |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_table_with_empty_cells(self):
        """Test aligning a table with empty cells."""
        table = """| Name | Age | City |
|---|---|---|
| Alice | | New York |
| Bob | 25 | |"""
        
        expected = """| Name  | Age | City     |
|-------|-----|----------|
| Alice |     | New York |
| Bob   | 25  |          |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_already_aligned_table(self):
        """Test that an already aligned table remains unchanged."""
        table = """| Name  | Age | City     |
|-------|-----|----------|
| Alice | 30  | New York |
| Bob   | 25  | LA       |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, table)
    
    def test_minimal_table(self):
        """Test aligning a minimal 2x2 table."""
        table = """| A | B |
|---|---|
| 1 | 2 |"""
        
        expected = """| A | B |
|---|---|
| 1 | 2 |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_table_with_extra_whitespace(self):
        """Test aligning a table with inconsistent whitespace."""
        table = """|Name|Age|City|
|---|---|---|
|Alice|30|New York|
|Bob|25|LA|"""
        
        expected = """| Name  | Age | City     |
|-------|-----|----------|
| Alice | 30  | New York |
| Bob   | 25  | LA       |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_empty_table(self):
        """Test handling of empty input."""
        result = align_markdown_table("")
        self.assertEqual(result, "")
    
    def test_single_row_table(self):
        """Test aligning a table with only header row."""
        table = "| Name | Age | City |"
        expected = "| Name | Age | City |"
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_table_with_long_content(self):
        """Test table with content of varying lengths."""
        table = """| Short | Medium Length | Very Long Content Here |
|---|---|---|
| A | B | C |
| 1 | 2 | 3 |"""
        
        expected = """| Short | Medium Length | Very Long Content Here |
|-------|---------------|------------------------|
| A     | B             | C                      |
| 1     | 2             | 3                      |"""
        
        result = align_markdown_table(table)
        self.assertEqual(result, expected)
    
    def test_preserves_line_structure(self):
        """Test that the number of rows is preserved."""
        table = """| A | B |
|---|---|
| 1 | 2 |
| 3 | 4 |
| 5 | 6 |"""
        
        result = align_markdown_table(table)
        self.assertEqual(len(result.split('\n')), 5)
    
    def test_unicode_content(self):
        """Test handling of unicode characters."""
        table = """| Name | Symbol |
|---|---|
| Alpha | α |
| Beta | β |"""
        
        result = align_markdown_table(table)
        # Should not crash and should maintain structure
        self.assertIn('Alpha', result)
        self.assertIn('β', result)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions."""
    
    def test_mismatched_columns(self):
        """Test handling of rows with different column counts."""
        table = """| A | B | C |
|---|---|
| 1 | 2 | 3 |"""
        
        # Should handle gracefully without crashing
        result = align_markdown_table(table)
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
    
    def test_only_divider_row(self):
        """Test table with only a divider row."""
        table = "|---|---|---|"
        result = align_markdown_table(table)
        self.assertIn('---', result)
    
    def test_table_with_trailing_newlines(self):
        """Test table with trailing newlines."""
        table = """| A | B |
|---|---|
| 1 | 2 |

"""
        result = align_markdown_table(table)
        # Should strip trailing newlines
        self.assertFalse(result.endswith('\n\n'))


def run_tests():
    """Run all tests with verbose output."""
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
