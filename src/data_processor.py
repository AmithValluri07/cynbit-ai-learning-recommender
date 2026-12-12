
from pathlib import Path

import pandas as pd


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

STUDENT_FILE = DATA_DIR / "students.csv"
MISSION_FILE = DATA_DIR / "learning_missions.csv"


REQUIRED_STUDENT_COLUMNS = [
    "student_id",
    "name",
    "python",
    "dsa",
    "sql",
    "machine_learning",
    "web_development",
]

REQUIRED_MISSION_COLUMNS = [
    "mission_id",
    "title",
    "description",
    "skills",
    "difficulty",
    "estimated_hours",
]


def load_students():
    """Load and validate student assessment data."""

    students = pd.read_csv(STUDENT_FILE)

    missing_columns = set(REQUIRED_STUDENT_COLUMNS) - set(students.columns)

    if missing_columns:
        raise ValueError(
            f"Student dataset is missing columns: {missing_columns}"
        )

    if students.empty:
        raise ValueError("Student dataset is empty.")

    score_columns = [
        "python",
        "dsa",
        "sql",
        "machine_learning",
        "web_development",
    ]

    for column in score_columns:
        students[column] = pd.to_numeric(
            students[column], errors="raise"
        )

        if not students[column].between(0, 100).all():
            raise ValueError(
                f"Invalid scores found in column: {column}"
            )

    if students["student_id"].duplicated().any():
        raise ValueError("Duplicate student IDs found.")

    return students


def load_learning_missions():
    """Load and validate available learning missions."""

    missions = pd.read_csv(MISSION_FILE)

    missing_columns = set(REQUIRED_MISSION_COLUMNS) - set(missions.columns)

    if missing_columns:
        raise ValueError(
            f"Learning mission dataset is missing columns: {missing_columns}"
        )

    if missions.empty:
        raise ValueError("Learning mission dataset is empty.")

    if missions["mission_id"].duplicated().any():
        raise ValueError("Duplicate mission IDs found.")

    missions["estimated_hours"] = pd.to_numeric(
        missions["estimated_hours"], errors="raise"
    )

    if (missions["estimated_hours"] <= 0).any():
        raise ValueError("Mission hours must be greater than zero.")

    return missions


def load_all_data():
    """Load both datasets and return them."""

    students = load_students()
    missions = load_learning_missions()

    return students, missions
