
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILL_QUERIES = {
    "python": (
        "python programming syntax functions loops "
        "data structures object oriented programming"
    ),
    "dsa": (
        "data structures algorithms arrays linked lists "
        "stacks queues trees graphs searching sorting "
        "dynamic programming problem solving"
    ),
    "sql": (
        "sql database queries joins aggregation indexing "
        "database design optimization"
    ),
    "machine_learning": (
        "machine learning artificial intelligence "
        "supervised learning regression classification "
        "clustering model evaluation deep learning "
        "neural networks data science"
    ),
    "web_development": (
        "web development frontend backend applications "
        "html css javascript rest api full stack"
    ),
}

MIN_SIMILARITY = 0.20


def recommend_for_student(student_analysis, missions, top_n=5):
    """
    Generate personalized learning recommendations
    using TF-IDF and cosine similarity.
    """

    improvement_areas = student_analysis["improvement_areas"]
    skill_levels = student_analysis["skill_levels"]

    if not improvement_areas:
        return []

    mission_documents = (
        missions["title"].fillna("")
        + " "
        + missions["description"].fillna("")
        + " "
        + missions["skills"].fillna("").str.replace(";", " ", regex=False)
    ).tolist()

    vectorizer = TfidfVectorizer(stop_words="english")
    mission_vectors = vectorizer.fit_transform(mission_documents)

    recommendations = []

    for skill in improvement_areas:

        skill_query = SKILL_QUERIES.get(
            skill,
            skill.replace("_", " ")
        )

        skill_vector = vectorizer.transform([skill_query])

        similarities = cosine_similarity(
            skill_vector,
            mission_vectors
        ).flatten()

        score = skill_levels[skill]["score"]

        gap_severity = (100 - score) / 100

        if score < 50:
            allowed_difficulties = ["Beginner"]
        elif score < 60:
            allowed_difficulties = ["Beginner", "Intermediate"]
        else:
            allowed_difficulties = [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]

        for index, similarity in enumerate(similarities):

            # Ignore missions with insufficient content relevance.
            if similarity < MIN_SIMILARITY:
                continue

            mission = missions.iloc[index]

            # Filter missions based on student proficiency.
            if mission["difficulty"] not in allowed_difficulties:
                continue

            final_score = (
                0.75 * similarity
                + 0.25 * gap_severity
            )

            recommendations.append({
                "mission_id": mission["mission_id"],
                "title": mission["title"],
                "description": mission["description"],
                "difficulty": mission["difficulty"],
                "estimated_hours": int(mission["estimated_hours"]),
                "target_skill": skill,
                "student_score": score,
                "similarity": round(float(similarity), 4),
                "recommendation_score": round(float(final_score), 4),
                "reason": (
                    f"Your {skill.replace('_', ' ')} score is "
                    f"{score}/100. This mission covers related "
                    f"learning topics."
                ),
            })

    recommendations.sort(
        key=lambda item: item["recommendation_score"],
        reverse=True
    )

    unique_recommendations = []
    seen_missions = set()

    for recommendation in recommendations:

        mission_id = recommendation["mission_id"]

        if mission_id not in seen_missions:
            unique_recommendations.append(recommendation)
            seen_missions.add(mission_id)

        if len(unique_recommendations) >= top_n:
            break

    return unique_recommendations

