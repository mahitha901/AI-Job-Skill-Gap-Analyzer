
from src.semantic_similarity import calculate_semantic_similarity

resume = """
Built predictive models using Python.
Worked with Pandas, NumPy and Machine Learning.
Developed an NLP-based academic project.
"""

job_description = """
Experience in developing machine learning algorithms.
Knowledge of Python programming and predictive analytics.
Understanding of Natural Language Processing.
"""

score = calculate_semantic_similarity(
    resume,
    job_description
)

print("Semantic Similarity Score:", score)
