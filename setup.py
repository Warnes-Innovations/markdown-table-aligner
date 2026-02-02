#!/usr/bin/env python3
"""
Setup script for markdown-table-aligner package.

This allows the package to be installed using:
    pip install .
or:
    python setup.py install
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="markdown-table-aligner",
    version="0.1.0",
    author="fccData Contributors",
    description="A utility for aligning markdown table columns to uniform widths",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/brianrathbone/fccData",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Text Processing :: Markup",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    entry_points={
        'console_scripts': [
            'align-markdown-table=markdown_table_aligner.aligner:main',
        ],
    },
    keywords="markdown table alignment formatting utility",
    project_urls={
        "Homepage": "https://github.com/brianrathbone/fccData",
        "Repository": "https://github.com/brianrathbone/fccData",
        "Issues": "https://github.com/brianrathbone/fccData/issues",
    },
)
