# Cynbit AI – Personalized Learning Recommendation System

**🚀 Live Demo:** https://cynbit-ai-learning-recommender.streamlit.app/

**💻 GitHub Repository:** https://github.com/AmithValluri07/cynbit-ai-learning-recommender

An AI-powered learning recommendation prototype that analyzes student skill levels, identifies knowledge gaps, and recommends personalized learning missions using Machine Learning and Natural Language Processing techniques.

## Project Overview

Students have different levels of knowledge across technical subjects. A generic learning path may not address each student's individual strengths and weaknesses.

This project demonstrates a personalized approach by analyzing student assessment scores and matching their improvement areas with relevant learning missions.

## Key Features

- Student skill assessment across Python, DSA, SQL, Machine Learning, and Web Development.
- Skill gap identification.
- Personalized learning recommendations using TF-IDF and cosine similarity.
- Recommendation ranking based on content similarity and skill-gap severity.
- Difficulty-based filtering.
- Personalized weekly learning roadmap.
- Interactive Streamlit dashboard.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Dashboard | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF Vectorization |
| Similarity | Cosine Similarity |
| Visualization | Matplotlib |
| Testing | Pytest |

## System Architecture

1. Data Input – Loads student scores and learning mission datasets.
2. Data Processing – Validates and prepares data.
3. Skill Analysis – Identifies strengths and improvement areas.
4. Recommendation Engine – Uses TF-IDF and cosine similarity.
5. Recommendation Ranking – Ranks suitable learning missions.
6. Roadmap Generation – Creates weekly learning plans.
7. Dashboard – Displays personalized insights.

## Recommendation Methodology

The system uses content-based filtering.

- TF-IDF converts mission descriptions into numerical vectors.
- Cosine similarity measures relevance.
- Difficulty filtering selects suitable missions.
- A ranking formula prioritizes relevant learning missions.

**Ranking Formula:**

`Recommendation Score = (0.75 × Similarity) + (0.25 × Skill Gap Severity)`

This score is a ranking mechanism, not prediction accuracy or model confidence.

## Project Structure

```text
cynbit-ai-learning-recommender/
├── app.py
├── README.md
├── requirements.txt
├── data/
├── src/
├── reports/
└── tests/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AmithValluri07/cynbit-ai-learning-recommender.git
cd cynbit-ai-learning-recommender
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## Running Tests

```bash
pytest -v
```

## Dataset Information

The project contains two sample datasets:

- `students.csv` – Student assessment scores.
- `learning_missions.csv` – Learning mission descriptions, skills, difficulty, and estimated hours.

**Data Disclaimer:** The included datasets are synthetic sample data created for demonstrating the recommendation system. They do not represent actual Cynbit student records or confidential company data.

## Limitations

- Uses content-based recommendation rather than supervised prediction.
- Recommendation quality depends on the available mission descriptions and skill mappings.
- Sample datasets are limited.
- Ranking scores should not be interpreted as model accuracy.

## Future Improvements

- Integration with learning management systems.
- Larger and more diverse learning datasets.
- Feedback-based recommendation refinement.
- Student progress tracking.
- Advanced recommendation evaluation.

## Author

**Amith Valluri**

GitHub: https://github.com/AmithValluri07

LinkedIn: https://www.linkedin.com/in/amith-valluri-280b99288/

---

**Project:** Cynbit AI – Personalized Learning Recommendation System

**Purpose:** Demonstration of Machine Learning and NLP techniques for personalized learning recommendations.
ques for personalized learning recommendations.
