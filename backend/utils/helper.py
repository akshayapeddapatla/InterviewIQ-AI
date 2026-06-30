"""
Helper functions.
"""

import json
from pathlib import Path

from backend.config import DATASET_DIR


def load_dataset(role: str):
    """
    Load interview questions for a given role.
    """

    filename = f"{role}.json"

    filepath = DATASET_DIR / filename

    if not filepath.exists():
        raise FileNotFoundError(
            f"Dataset not found: {filename}"
        )

    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def calculate_average(scores):
    """
    Calculate average score.
    """

    if len(scores) == 0:
        return 0

    return round(sum(scores) / len(scores), 2)