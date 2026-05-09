"""
CSV I/O Utilities
=================

Shared helpers for reading and writing CSV files used by DPPU-LZ
analysis scripts.  Both functions handle directory creation and
enforce UTF-8 encoding to avoid platform-specific codec issues.

Usage::

    from dppu.utils.io import read_csv, write_csv

    rows = read_csv("data/phase2/my_table.csv")
    write_csv("data/phase2/output.csv", ["col_a", "col_b"], rows)
"""

from __future__ import annotations

import csv
import os
from typing import Iterable


def read_csv(path: str) -> list[dict[str, str]]:
    """
    Read a CSV file and return its rows as a list of dicts.

    Args:
        path: Absolute or relative path to the CSV file.

    Returns:
        List of row dicts mapping column name to string value.
    """
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(
    path: str,
    fieldnames: Iterable[str],
    rows: Iterable[dict[str, str]],
) -> None:
    """
    Write rows to a CSV file, creating parent directories as needed.

    Args:
        path:       Absolute or relative path for the output file.
        fieldnames: Column names in order.
        rows:       Iterable of row dicts.
    """
    rows = list(rows)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(fieldnames), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)
