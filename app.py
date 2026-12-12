
import html
from io import StringIO

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from src.data_processor import load_all_data
from src.skill_analyzer import analyze_student_skills
from src.recommendation_engine import recommend_for_student
from src.roadmap_generator import generate_learning_roadmap


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Cynbit Learn AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

BG = "#101014"
PANEL = "#19191F"
PANEL_LIGHT = "#202027"
BORDER = "#303039"
CORAL = "#FF5A5F"
CORAL_DARK = "#E8464D"
LAVENDER = "#B9A7C9"
WHITE = "#F5F3F5"
MUTED = "#A5A1AA"


st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    .stApp {{
        background: {BG};
        color: {WHITE};
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    /* SOLID CORAL SIDEBAR */
    [data-testid="stSidebar"] {{
        background: #FF5A5F !important;
        border-right: 1px solid #FF5A5F;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: #FF5A5F !important;
    }}

    /* Sidebar text */
    [data-testid="stSidebar"] * {{
        color: #FFFFFF;
    }}

    /* Sidebar dropdown - BLACK */
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {{
        background: #000000 !important;
        border: 1px solid rgba(255, 255, 255, 0.28);
    }}

    /* Sidebar dropdown options */
    [data-testid="stSidebar"] [role="listbox"],
    [data-testid="stSidebar"] [role="option"] {{
        background: #000000;
        color: #FFFFFF;
    }}

    /* Sidebar metric cards - BLACK */
    [data-testid="stSidebar"] [data-testid="stMetric"] {{
        background: #000000 !important;
        border: 1px solid rgba(255, 255, 255, 0.16);
        border-radius: 10px;
    }}

    .block-container {{
        max-width: 1500px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }}

    h1, h2, h3 {{
        color: {WHITE} !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }}

    p, label {{
        color: #C6C1CA;
    }}

    .brand {{
        font-size: 21px;
        font-weight: 800;
        letter-spacing: -0.8px;
        color: white;
    }}

    .brand-accent {{
        color: {CORAL};
    }}

    .brand-subtitle {{
        color: #FFFFFF;
        font-size: 10px;
        letter-spacing: 2px;
        margin-top: 4px;
    }}

    .topbar {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 13px;
        padding: 15px 20px;
        margin-bottom: 25px;
    }}

    .topbar-label {{
        color: {MUTED};
        font-size: 11px;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }}

    .topbar-value {{
        color: {WHITE};
        font-size: 14px;
        font-weight: 700;
        margin-top: 4px;
    }}

    .hero {{
        background: linear-gradient(
            115deg,
            #242027 0%,
            #1B1A21 65%,
            #2A191D 100%
        );
        border: 1px solid #443139;
        border-radius: 17px;
        padding: 25px 27px;
        margin-bottom: 23px;
        position: relative;
    }}

    .eyebrow {{
        color: {CORAL};
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }}

    .hero-title {{
        font-size: 29px;
        line-height: 1.25;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -1px;
    }}

    .hero-description {{
        color: #B8B2BD;
        font-size: 13px;
        margin-top: 9px;
        line-height: 1.7;
    }}

    .hero-user {{
        display: inline-block;
        margin-top: 17px;
        background: #34252B;
        color: #FFB0B2;
        padding: 7px 12px;
        border-radius: 7px;
        font-size: 12px;
        border: 1px solid #634047;
    }}

    .metric-card {{
        background: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 13px;
        padding: 17px;
        min-height: 116px;
    }}

    .metric-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
    }}

    .metric-label {{
        color: {MUTED};
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1px;
    }}

    .metric-icon {{
        color: {CORAL};
        font-size: 17px;
    }}

    .metric-value {{
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
        margin-top: 12px;
        letter-spacing: -1px;
    }}

    .metric-note {{
        color: #85818B;
        font-size: 10px;
        margin-top: 4px;
    }}

    .panel {{
        background: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 19px;
        margin-bottom: 15px;
    }}

    .panel-heading {{
        color: {WHITE};
        font-size: 15px;
        font-weight: 700;
        margin-bottom: 4px;
    }}

    .panel-subtitle {{
        color: {MUTED};
        font-size: 11px;
        margin-bottom: 15px;
    }}

    .mission-card {{
        background: {PANEL};
        border: 1px solid {BORDER};
        border-left: 3px solid {CORAL};
        border-radius: 11px;
        padding: 17px;
        margin-bottom: 12px;
    }}

    .mission-number {{
        color: {CORAL};
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.4px;
    }}

    .mission-title {{
        color: #FFFFFF;
        font-size: 16px;
        font-weight: 700;
        margin-top: 7px;
    }}

    .mission-description {{
        color: {MUTED};
        font-size: 12px;
        line-height: 1.6;
        margin-top: 7px;
    }}

    .tag {{
        display: inline-block;
        color: #E5D9EB;
        background: #302A36;
        border: 1px solid #493B50;
        border-radius: 5px;
        padding: 5px 9px;
        margin: 9px 5px 0 0;
        font-size: 10px;
    }}

    .week-card {{
        background: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 11px;
        padding: 16px;
        margin-bottom: 11px;
    }}

    .week-heading {{
        color: white;
        font-weight: 700;
        font-size: 14px;
    }}

    .week-hours {{
        color: {CORAL};
        font-size: 12px;
        font-weight: 700;
    }}

    .week-mission {{
        background: {PANEL_LIGHT};
        border-radius: 8px;
        border-left: 2px solid {CORAL};
        padding: 11px;
        margin-top: 10px;
    }}

    .week-mission-title {{
        color: #F4F0F5;
        font-size: 12px;
        font-weight: 600;
    }}

    .week-mission-info {{
        color: {MUTED};
        font-size: 10px;
        margin-top: 5px;
    }}

    .status-pill {{
        display: inline-block;
        background: #39252B;
        color: #FF969A;
        border: 1px solid #674047;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 700;
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        border-bottom: 1px solid {BORDER};
    }}

    .stTabs [data-baseweb="tab"] {{
        color: {MUTED};
        font-size: 13px;
        font-weight: 600;
        padding: 12px 16px;
    }}

    .stTabs [aria-selected="true"] {{
        color: {CORAL} !important;
        border-bottom-color: {CORAL} !important;
    }}

    .stButton button {{
        background: {CORAL};
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        font-weight: 700;
    }}

    .stButton button:hover {{
        background: {CORAL_DARK};
        color: white;
        border: none;
    }}

    .stDownloadButton button {{
        background: {CORAL};
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 700;
    }}

    .stDownloadButton button:hover {{
        background: {CORAL_DARK};
        color: white;
    }}

    div[data-testid="stMetric"] {{
        background: {PANEL};
        border: 1px solid {BORDER};
        padding: 13px;
        border-radius: 10px;
    }}

    div[data-testid="stMetricLabel"] {{
        color: {MUTED};
    }}

    div[data-testid="stMetricValue"] {{
        color: white;
    }}

    div[data-baseweb="select"] > div {{
        background: {PANEL_LIGHT};
        border-color: {BORDER};
    }}

    div[data-testid="stSlider"] {{
        padding-top: 10px;
    }}

    hr {{
        border-color: {BORDER};
    }}

    /* DETAILED SKILL ASSESSMENT TABLE */
    .section-header {{
        background: {CORAL};
        color: #FFFFFF;
        border: 1px solid {CORAL};
        border-radius: 9px;
        padding: 11px 15px;
        margin: 8px 0 12px 0;
        font-size: 15px;
        font-weight: 800;
        letter-spacing: 0.2px;
    }}

    .assessment-table {{
        width: 100%;
        border-collapse: collapse;
        border-radius: 9px;
        overflow: hidden;
        border: 1px solid {BORDER};
        font-size: 13px;
    }}

    .assessment-table th {{
        background: {CORAL};
        color: #FFFFFF;
        text-align: left;
        padding: 12px 14px;
        font-weight: 800;
        border: 1px solid {CORAL};
    }}

    .assessment-table td {{
        background: {PANEL};
        color: #FFFFFF;
        padding: 11px 14px;
        border-bottom: 1px solid {BORDER};
    }}

    .assessment-table tr:last-child td {{
        border-bottom: none;
    }}

    .footer {{
        text-align: center;
        color: #77727D;
        font-size: 11px;
        padding: 20px 0 5px 0;
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# DATA LOADING
# =========================================================

@st.cache_data
def get_project_data():
    return load_all_data()


try:
    students, missions = get_project_data()
except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        f"""
        <div style="padding: 15px 5px 20px 5px;">
            <div class="brand">
                CYNBIT<span class="brand-accent">.</span>
            </div>
            <div class="brand-subtitle">
                LEARN AI INTELLIGENCE
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown("#### STUDENT WORKSPACE")

    student_options = {
        f"{row['name']}  ·  {row['student_id']}": row["student_id"]
        for _, row in students.iterrows()
    }

    selected_label = st.selectbox(
        "Select learner",
        list(student_options.keys()),
    )

    student_id = student_options[selected_label]

    student = students[
        students["student_id"] == student_id
    ].iloc[0]

    st.markdown("---")

    st.markdown("#### LEARNING SETTINGS")

    hours_per_week = st.slider(
        "Weekly study availability",
        min_value=2,
        max_value=20,
        value=5,
        step=1,
        help="Choose how many hours the student can study each week.",
    )

    st.markdown("---")

    st.markdown("#### DATA OVERVIEW")

    st.metric("Registered demo students", len(students))
    st.metric("Learning missions", len(missions))

    st.markdown("---")

    st.markdown(
        """
        <div style="color:#FFFFFF;font-size:11px;line-height:1.8;">
            <b style="color:#FFFFFF;">CYNBIT LEARN AI</b><br>
            Personalized learning intelligence<br><br>
            Demo environment<br>
            Synthetic student data
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# STUDENT ANALYSIS
# =========================================================

analysis = analyze_student_skills(student)

recommendations = recommend_for_student(
    analysis,
    missions,
    top_n=5,
)

roadmap = generate_learning_roadmap(
    recommendations,
    hours_per_week=hours_per_week,
)

skill_levels = analysis["skill_levels"]
strengths = analysis["strengths"]
improvement_areas = analysis["improvement_areas"]

average_score = sum(
    item["score"] for item in skill_levels.values()
) / len(skill_levels)


# =========================================================
# TOP NAVIGATION STRIP
# =========================================================

st.markdown(
    f"""
    <div class="topbar">
        <div>
            <div class="topbar-label">WORKSPACE / OVERVIEW</div>
            <div class="topbar-value">Student Analytics Dashboard</div>
        </div>
        <div style="text-align:right;">
            <div class="topbar-label">CURRENT LEARNER</div>
            <div class="topbar-value">
                {html.escape(str(student['name']))}
                &nbsp; <span style="color:{CORAL};">●</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# HERO
# =========================================================

st.markdown(
    f"""
    <div class="hero">
        <div class="eyebrow">✦ AI-POWERED LEARNING ANALYTICS</div>
        <div class="hero-title">
            Understand skills.<br>
            Build better learning journeys.
        </div>
        <div class="hero-description">
            Analyze learner proficiency, discover skill gaps and generate
            personalized learning recommendations using machine learning
            and natural language processing.
        </div>
        <div class="hero-user">
            LEARNER &nbsp; / &nbsp;
            {html.escape(str(student['name']))}
            &nbsp; · &nbsp;
            {html.escape(str(student['student_id']))}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# METRIC CARDS
# =========================================================

kpi_columns = st.columns(4)

kpis = [
    (
        "AVERAGE PROFICIENCY",
        f"{average_score:.1f}%",
        "Across all five skills",
        "◉",
    ),
    (
        "SKILL GAPS",
        str(len(improvement_areas)),
        "Areas requiring attention",
        "⌁",
    ),
    (
        "RECOMMENDATIONS",
        str(len(recommendations)),
        "Relevant learning missions",
        "✧",
    ),
    (
        "LEARNING DURATION",
        f"{roadmap['estimated_weeks']} W",
        f"{roadmap['total_hours']} total learning hours",
        "◷",
    ),
]

for column, (label, value, note, symbol) in zip(kpi_columns, kpis):

    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-top">
                    <div class="metric-label">{label}</div>
                    <div class="metric-icon">{symbol}</div>
                </div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


st.write("")


# =========================================================
# MAIN NAVIGATION
# =========================================================

overview_tab, recommendation_tab, roadmap_tab, directory_tab = st.tabs(
    [
        "◈  Overview",
        "✧  Recommendations",
        "▤  Learning Roadmap",
        "▦  Student Directory",
    ]
)


# =========================================================
# OVERVIEW
# =========================================================

with overview_tab:

    chart_col, insights_col = st.columns(
        [1.65, 1],
        gap="large",
    )

    with chart_col:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-heading">Skill Performance</div>
                <div class="panel-subtitle">
                    Current learner proficiency across assessed domains
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        skill_names = [
            skill.replace("_", " ").title()
            for skill in skill_levels
        ]

        skill_scores = [
            item["score"] for item in skill_levels.values()
        ]

        chart_colors = [
            CORAL if score < 50
            else LAVENDER if score < 80
            else "#E8E1E9"
            for score in skill_scores
        ]

        fig, ax = plt.subplots(figsize=(8, 4.2))

        fig.patch.set_facecolor(PANEL)
        ax.set_facecolor(PANEL)

        bars = ax.barh(
            skill_names,
            skill_scores,
            height=0.48,
            color=chart_colors,
            edgecolor="none",
        )

        ax.invert_yaxis()
        ax.set_xlim(0, 110)

        ax.tick_params(
            axis="both",
            colors="#BDB6C2",
            labelsize=10,
            length=0,
        )

        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.grid(
            axis="x",
            color="#393640",
            linewidth=0.7,
            alpha=0.7,
        )

        ax.set_axisbelow(True)

        for spine in ax.spines.values():
            spine.set_visible(False)

        for bar, score in zip(bars, skill_scores):
            ax.text(
                score + 2,
                bar.get_y() + bar.get_height() / 2,
                f"{score:.0f}",
                va="center",
                color=WHITE,
                fontsize=10,
                fontweight="bold",
            )

        ax.set_xlabel(
            "Proficiency score",
            color=MUTED,
            fontsize=9,
            labelpad=10,
        )

        fig.tight_layout(pad=2)

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with insights_col:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-heading">Learner Insights</div>
                <div class="panel-subtitle">
                    Automatically identified skill strengths and gaps
                </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("**✦ Strong capabilities**")

        if strengths:
            for skill in strengths:
                score = skill_levels[skill]["score"]
                st.markdown(
                    f"""
                    <div style="padding:8px 0;border-bottom:1px solid {BORDER};">
                        <span style="color:#F0EAF2;">
                            {html.escape(skill.replace('_', ' ').title())}
                        </span>
                        <span style="float:right;color:{LAVENDER};font-weight:700;">
                            {score:.0f}/100
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("No strong skills identified.")

        st.write("")
        st.markdown("**↗ Areas to improve**")

        if improvement_areas:
            for skill in improvement_areas:
                score = skill_levels[skill]["score"]
                st.markdown(
                    f"""
                    <div style="padding:8px 0;border-bottom:1px solid {BORDER};">
                        <span style="color:#F0EAF2;">
                            {html.escape(skill.replace('_', ' ').title())}
                        </span>
                        <span style="float:right;color:{CORAL};font-weight:700;">
                            {score:.0f}/100
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.success("No improvement areas identified.")

        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")

    st.markdown(
        '<div class="section-header">Detailed Skill Assessment</div>',
        unsafe_allow_html=True,
    )

    assessment_rows = ""

    for skill, details in skill_levels.items():
        assessment_rows += f"""
            <tr>
                <td>{html.escape(skill.replace("_", " ").title())}</td>
                <td>{float(details["score"]):.0f}/100</td>
                <td>{html.escape(str(details["level"]))}</td>
            </tr>
        """

    assessment_html = f"""
    <table class="assessment-table">
        <thead>
            <tr>
                <th>Skill</th>
                <th>Score</th>
                <th>Proficiency</th>
            </tr>
        </thead>
        <tbody>
            {assessment_rows}
        </tbody>
    </table>
    """

    st.html(assessment_html)


# =========================================================
# RECOMMENDATIONS
# =========================================================

with recommendation_tab:

    st.markdown("### Personalized Learning Missions")

    st.caption(
        "Recommendations combine content similarity, skill-gap severity "
        "and difficulty suitability."
    )

    if recommendations:

        for index, mission in enumerate(recommendations, start=1):

            st.markdown(
                f"""
                <div class="mission-card">
                    <div class="mission-number">
                        RECOMMENDED MISSION / {index:02d}
                    </div>
                    <div class="mission-title">
                        {html.escape(str(mission['title']))}
                    </div>
                    <div class="mission-description">
                        {html.escape(str(mission['description']))}
                    </div>
                    <div>
                        <span class="tag">
                            TARGET · {html.escape(str(mission['target_skill']).replace('_', ' ').title())}
                        </span>
                        <span class="tag">
                            {html.escape(str(mission['difficulty']).upper())}
                        </span>
                        <span class="tag">
                            {mission['estimated_hours']} HOURS
                        </span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Content similarity",
                f"{mission['similarity']:.4f}",
            )

            c2.metric(
                "Ranking score",
                f"{mission['recommendation_score']:.4f}",
            )

            c3.metric(
                "Current skill",
                f"{mission['student_score']:.0f}/100",
            )

            st.caption(f"Why this mission? {mission['reason']}")

    else:

        st.info(
            "No missions currently meet the recommendation relevance "
            "and difficulty criteria for this learner."
        )


# =========================================================
# ROADMAP
# =========================================================

with roadmap_tab:

    st.markdown("### Personalized Learning Timeline")

    st.caption(
        f"Weekly capacity: {hours_per_week} hours. "
        "Change this value in the sidebar to recalculate the schedule."
    )

    if roadmap["weekly_plan"]:

        c1, c2, c3 = st.columns(3)

        c1.metric("Total missions", roadmap["total_missions"])
        c2.metric("Total hours", f"{roadmap['total_hours']}h")
        c3.metric("Estimated duration", f"{roadmap['estimated_weeks']} weeks")

        st.write("")

        for week in roadmap["weekly_plan"]:

            with st.expander(
                f"WEEK {week['week']}     ·     "
                f"{week['total_hours']} / {hours_per_week} HOURS",
                expanded=(week["week"] == 1),
            ):

                st.progress(
                    min(
                        week["total_hours"] / hours_per_week,
                        1.0,
                    )
                )

                for mission in week["missions"]:

                    st.markdown(
                        f"""
                        <div class="week-mission">
                            <div class="week-mission-title">
                                {html.escape(str(mission['title']))}
                            </div>
                            <div class="week-mission-info">
                                {html.escape(str(mission['target_skill']).replace('_', ' ').title())}
                                &nbsp; · &nbsp;
                                {html.escape(str(mission['difficulty']))}
                                &nbsp; · &nbsp;
                                {mission['allocated_hours']} hours this week
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.caption(mission["learning_objective"])

        export_rows = []

        for week in roadmap["weekly_plan"]:
            for mission in week["missions"]:
                export_rows.append({
                    "Week": week["week"],
                    "Mission": mission["title"],
                    "Target Skill": mission["target_skill"],
                    "Difficulty": mission["difficulty"],
                    "Hours This Week": mission["allocated_hours"],
                    "Total Mission Hours": mission["total_mission_hours"],
                })

        export_df = pd.DataFrame(export_rows)

        buffer = StringIO()
        export_df.to_csv(buffer, index=False)

        st.download_button(
            "↓  Export Learning Roadmap",
            data=buffer.getvalue(),
            file_name=f"{student_id}_learning_roadmap.csv",
            mime="text/csv",
            use_container_width=True,
        )

    else:

        st.info(
            "No roadmap is available because no relevant missions "
            "were recommended."
        )


# =========================================================
# STUDENT DIRECTORY
# =========================================================

with directory_tab:

    st.markdown("### Student Performance Directory")

    st.caption(
        "Explore the synthetic learner dataset and compare skill scores."
    )

    directory = students.copy()

    skill_columns = [
        "python",
        "dsa",
        "sql",
        "machine_learning",
        "web_development",
    ]

    directory["Average Score"] = (
        directory[skill_columns].mean(axis=1).round(1)
    )

    directory = directory.rename(
        columns={
            "student_id": "Student ID",
            "name": "Student Name",
            "python": "Python",
            "dsa": "DSA",
            "sql": "SQL",
            "machine_learning": "Machine Learning",
            "web_development": "Web Development",
        }
    )

    st.dataframe(
        directory,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("#### Average class proficiency")

    averages = students[skill_columns].mean().round(1)

    class_chart = pd.DataFrame({
        "Skill": [
            name.replace("_", " ").title()
            for name in averages.index
        ],
        "Average Score": averages.values,
    }).set_index("Skill")

    st.bar_chart(
        class_chart,
        y="Average Score",
        color=CORAL,
        height=350,
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        <span style="color:#FF5A5F;font-weight:800;">
            CYNBIT. LEARN AI
        </span>
        <br>
        AI-Powered Personalized Learning Recommendation System
        <br><br>
        Python · Streamlit · Scikit-learn · TF-IDF · Cosine Similarity
        <br>
        Demonstration uses synthetic student and learning mission data.
    </div>
    """,
    unsafe_allow_html=True,
)
