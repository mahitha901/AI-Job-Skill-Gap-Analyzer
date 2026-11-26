
from src.text_similarity import calculate_text_similarity

resume = """
Python, Java, Machine Learning, SQL,
Pandas, NumPy, NLP and Scikit-learn.
"""

job_description = """
We need an AI ML Engineer with Python,
Machine Learning, SQL, TensorFlow,
Pandas, NumPy and Deep Learning.
"""

score = calculate_text_similarity(
    resume,
    job_description
)

print("Text Similarity Score:", score, "%")
