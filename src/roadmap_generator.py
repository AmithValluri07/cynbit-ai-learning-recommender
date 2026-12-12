
def generate_learning_roadmap(recommendations, hours_per_week=5):
    """
    Generate a weekly learning roadmap.
    Long missions are split across multiple weeks.
    """

    if hours_per_week <= 0:
        raise ValueError("Hours per week must be greater than zero.")

    if not recommendations:
        return {
            "total_missions": 0,
            "total_hours": 0,
            "estimated_weeks": 0,
            "weekly_plan": [],
        }

    ordered_recommendations = sorted(
        recommendations,
        key=lambda item: (
            item["student_score"],
            -item["recommendation_score"]
        )
    )

    weekly_plan = []
    current_week = 1
    remaining_hours = hours_per_week
    total_hours = 0

    for mission in ordered_recommendations:
        mission_remaining = mission["estimated_hours"]
        total_hours += mission_remaining

        while mission_remaining > 0:

            allocated_hours = min(
                mission_remaining,
                remaining_hours
            )

            if not weekly_plan or weekly_plan[-1]["week"] != current_week:
                weekly_plan.append({
                    "week": current_week,
                    "missions": [],
                    "total_hours": 0,
                })

            weekly_plan[-1]["missions"].append({
                "mission_id": mission["mission_id"],
                "title": mission["title"],
                "target_skill": mission["target_skill"],
                "difficulty": mission["difficulty"],
                "allocated_hours": allocated_hours,
                "total_mission_hours": mission["estimated_hours"],
                "learning_objective": mission["description"],
            })

            weekly_plan[-1]["total_hours"] += allocated_hours

            mission_remaining -= allocated_hours
            remaining_hours -= allocated_hours

            if remaining_hours == 0:
                current_week += 1
                remaining_hours = hours_per_week

    return {
        "total_missions": len(ordered_recommendations),
        "total_hours": total_hours,
        "estimated_weeks": len(weekly_plan),
        "weekly_plan": weekly_plan,
    }
