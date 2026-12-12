# Cynbit AI – Personalized Learning Recommendation System

An AI-powered learning recommendation prototype that analyzes student skill levels, identifies knowledge gaps, and recommends personalized learning missions using Machine Learning and Natural Language Processing techniques.

## Project Overview

Students have different levels of knowledge across technical subjects. A generic learning path may not address each student's individual strengths and weaknesses.

This project demonstrates a personalized approach by analyzing student assessment scores and matching their improvement areas with relevant learning missions.

## Key Features

- **Student Skill Assessment:** Evaluates proficiency across Python, DSA, SQL, Machine Learning, and Web Development.
- **Skill Gap Identification:** Identifies strengths and areas requiring improvement.
- **Personalized Recommendations:** Uses TF-IDF vectorization and cosine similarity to match learning missions with student skill gaps.
- **Difficulty Filtering:** Filters recommendations according to student proficiency.
- **Recommendation Ranking:** Combines content similarity and skill-gap severity to prioritize relevant missions.
- **Learning Roadmap:** Generates a weekly learning plan based on estimated mission hours and available study time.
- **Interactive Dashboard:** Presents student insights, recommendations, and learning progress through Streamlit.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF Vectorization |
| Similarity Measurement | Cosine Similarity |
| Visualization | Matplotlib |
| Testing | Pytest |

## System Architecture

1. **Data Input:** Loads student assessment scores and learning mission information from CSV files.
2. **Data Processing:** Validates datasets and prepares the information for analysis.
3. **Skill Analysis:** Classifies student proficiency and identifies improvement areas.
4. **Recommendation Engine:** Converts learning mission descriptions into TF-IDF vectors and calculates cosine similarity.
5. **Recommendation Ranking:** Ranks suitable missions using similarity and skill-gap severity.
6. **Roadmap Generation:** Organizes selected learning missions into a weekly study plan.
7. **Dashboard:** Displays personalized insights and recommendations through Streamlit.

## Recommendation Methodology

The recommendation engine uses content-based filtering.

- TF-IDF converts mission descriptions into numerical feature vectors.
- Cosine similarity measures the relevance between student skill gaps and learning missions.
- Difficulty filtering helps avoid recommending missions that are unsuitable for the student's proficiency.
- A ranking score combines content similarity and skill-gap severity.

**Ranking formula:**

`Recommendation Score = (0.75 × Similarity) + (0.25 × Skill Gap Severity)`

This score is a ranking mechanism, not a prediction accuracy or model confidence score.

## Project Structure

```text
cynbit-ai-learning-recommender/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── students.csv
│   └── learning_missions.csv
│
├── src/
│   ├── __init__.py
│   ├── data_processor.py
│   ├── skill_analyzer.py
│   ├── recommendation_engine.py
│   └── roadmap_generator.py
│
├── reports/
│   ├── AI_Opportunity_Report.md
│   └── Technical_Approach_Report.md
│
└── tests/
    ├── __init__.py
    └── test_recommendations.py
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/AmithValluri07/cynbit-ai-learning-recommender.git
cd cynbit-ai-learning-recommender
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, normally at:

`http://localhost:8501`

## Running Tests

Execute the test suite from the project root:

```bash
pytest -v
```

## Dataset Information

The prototype includes two CSV datasets:

- `students.csv`: Contains sample student assessment scores across five technical skills.
- `learning_missions.csv`: Contains sample learning missions, descriptions, associated skills, difficulty levels, and estimated hours.

**Data Disclaimer:** The included datasets are synthetic sample data created for demonstrating the recommendation system. They do not represent actual Cynbit student records or confidential company data.

## Limitations

- The current prototype uses content-based recommendation rather than a supervised prediction model.
- Recommendation quality depends on the available mission descriptions and skill mappings.
- The sample dataset is limited and should be expanded and validated before real-world use.
- The recommendation ranking score should not be interpreted as model accuracy.
- The roadmap is a planning aid and does not guarantee learning outcomes.

## Future Improvements

- Integration with real learning management systems.
- Larger and more diverse learning datasets.
- Feedback-based recommendation refinement.
- Student progress tracking.
- Advanced recommendation techniques and evaluation.

## Author

**Amith Valluri**

GitHub: https://github.com/AmithValluri07

LinkedIn: https://www.linkedin.com/in/amith-valluri-280b99288/

---

**Project:** Cynbit AI – Personalized Learning Recommendation System

**Purpose:** Demonstration of Machine Learning and NLP techniques for personalized learning recommendations.
