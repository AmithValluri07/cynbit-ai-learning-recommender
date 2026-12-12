
import pandas as pd
import pytest

from src.data_processor import load_students, load_learning_missions
from src.skill_analyzer import analyze_student_skills
from src.recommendation_engine import recommend_for_student


# --------------------------------------------------
# DATA LOADING TESTS
# --------------------------------------------------

def test_load_students():
    students = load_students()

    assert not students.empty
    assert len(students) == 8
    assert "student_id" in students.columns
    assert "python" in students.columns


def test_load_learning_missions():
    missions = load_learning_missions()

    assert not missions.empty
    assert len(missions) == 10
    assert "mission_id" in missions.columns
    assert "difficulty" in missions.columns


def test_student_scores_are_within_valid_range():
    students = load_students()

    score_columns = [
        "python",
        "dsa",
        "sql",
        "machine_learning",
        "web_development",
    ]

    for column in score_columns:
        assert students[column].between(0, 100).all()


# --------------------------------------------------
# SKILL ANALYSIS TESTS
# --------------------------------------------------

def test_analyze_student_skills():
    students = load_students()
    student = students.iloc[0]

    result = analyze_student_skills(student)

    assert result["student_id"] == student["student_id"]
    assert result["student_name"] == student["name"]
    assert "skill_levels" in result
    assert "strengths" in result
    assert "improvement_areas" in result


def test_skill_proficiency_classification():
    student = pd.Series({
        "student_id": "TEST01",
        "name": "Test Student",
        "python": 85,
        "dsa": 45,
        "sql": 70,
        "machine_learning": 35,
        "web_development": 60,
    })

    result = analyze_student_skills(student)

    assert result["skill_levels"]["python"]["level"] == "Strong"
    assert result["skill_levels"]["dsa"]["level"] == "Needs Improvement"
    assert result["skill_levels"]["sql"]["level"] == "Intermediate"
    assert result["skill_levels"]["machine_learning"]["level"] == "Needs Improvement"
    assert result["skill_levels"]["web_development"]["level"] == "Intermediate"


def test_skill_analysis_identifies_strengths_and_gaps():
    student = pd.Series({
        "student_id": "TEST02",
        "name": "Another Student",
        "python": 90,
        "dsa": 40,
        "sql": 85,
        "machine_learning": 35,
        "web_development": 70,
    })

    result = analyze_student_skills(student)

    assert set(result["strengths"]) == {"python", "sql"}

    assert set(result["improvement_areas"]) == {
        "dsa",
        "machine_learning",
    }


# --------------------------------------------------
# RECOMMENDATION ENGINE TESTS
# --------------------------------------------------

def create_test_missions():
    return pd.DataFrame([
        {
            "mission_id": "M101",
            "title": "DSA Foundations",
            "description": (
                "Learn arrays linked lists stacks queues "
                "searching sorting and algorithms"
            ),
            "skills": "dsa;algorithms;problem-solving",
            "difficulty": "Beginner",
            "estimated_hours": 15,
        },
        {
            "mission_id": "M102",
            "title": "Advanced DSA",
            "description": (
                "Practice trees graphs dynamic programming "
                "and advanced algorithms"
            ),
            "skills": "dsa;algorithms;advanced",
            "difficulty": "Advanced",
            "estimated_hours": 20,
        },
    ])


def create_test_analysis(score=45):
    return {
        "improvement_areas": ["dsa"],
        "skill_levels": {
            "dsa": {
                "score": score,
                "level": "Needs Improvement",
            }
        },
    }


def test_recommendation_generation():
    missions = create_test_missions()
    analysis = create_test_analysis()

    recommendations = recommend_for_student(
        analysis,
        missions,
    )

    assert len(recommendations) > 0
    assert recommendations[0]["mission_id"] == "M101"
    assert recommendations[0]["target_skill"] == "dsa"


def test_recommendations_respect_difficulty():
    missions = create_test_missions()
    analysis = create_test_analysis(score=45)

    recommendations = recommend_for_student(
        analysis,
        missions,
    )

    assert all(
        item["difficulty"] == "Beginner"
        for item in recommendations
    )


def test_recommendations_return_empty_for_no_skill_gaps():
    missions = create_test_missions()

    analysis = {
        "improvement_areas": [],
        "skill_levels": {},
    }

    recommendations = recommend_for_student(
        analysis,
        missions,
    )

    assert recommendations == []


def test_recommendation_limit_and_unique_missions():
    missions = pd.concat(
        [create_test_missions()] * 3,
        ignore_index=True,
    )

    # Give repeated rows unique IDs for this test.
    missions["mission_id"] = [
        f"M{i:03d}" for i in range(1, len(missions) + 1)
    ]

    analysis = create_test_analysis()

    recommendations = recommend_for_student(
        analysis,
        missions,
        top_n=2,
    )

    mission_ids = [
        item["mission_id"]
        for item in recommendations
    ]

    assert len(recommendations) <= 2
    assert len(mission_ids) == len(set(mission_ids))
