
import pandas as pd


SKILL_COLUMNS = [
    "python",
    "dsa",
    "sql",
    "machine_learning",
    "web_development",
]

SKILL_THRESHOLD = 60


def analyze_student_skills(student):
    """
    Analyze an individual student's assessment scores.

    Returns skill levels, strengths, and improvement areas.
    """

    skill_levels = {}

    for skill in SKILL_COLUMNS:
        score = float(student[skill])

        if score < SKILL_THRESHOLD:
            level = "Needs Improvement"
        elif score < 80:
            level = "Intermediate"
        else:
            level = "Strong"

        skill_levels[skill] = {
            "score": score,
            "level": level,
        }

    strengths = [
        skill
        for skill, details in skill_levels.items()
        if details["level"] == "Strong"
    ]

    improvement_areas = [
        skill
        for skill, details in skill_levels.items()
        if details["level"] == "Needs Improvement"
    ]

    return {
        "student_id": student["student_id"],
        "student_name": student["name"],
        "skill_levels": skill_levels,
        "strengths": strengths,
        "improvement_areas": improvement_areas,
    }


def analyze_all_students(students):
    """Analyze the skill profiles of all students."""

    results = []

    for _, student in students.iterrows():
        analysis = analyze_student_skills(student)
        results.append(analysis)

    return results
