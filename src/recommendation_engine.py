
def generate_recommendations(missing_skills):

    recommendations = {

        "data analysis": {
            "priority": "High",
            "topics": [
                "Data Cleaning",
                "Handling Missing Values",
                "Exploratory Data Analysis",
                "Data Visualization",
                "Statistical Analysis"
            ],
            "project": "Build a Student Performance Analysis Dashboard",
            "resource": "Kaggle Learn - Data Analysis",
            "link": "https://www.kaggle.com/learn"
        },

        "deep learning": {
            "priority": "High",
            "topics": [
                "Artificial Neural Networks",
                "Activation Functions",
                "Forward Propagation",
                "Backpropagation",
                "CNN and RNN"
            ],
            "project": "Build an Image Classification System",
            "resource": "Deep Learning Specialization - DeepLearning.AI",
            "link": "https://www.deeplearning.ai/courses/deep-learning-specialization/"
        },

        "tensorflow": {
            "priority": "High",
            "topics": [
                "TensorFlow Basics",
                "Tensors and Operations",
                "Building Neural Networks",
                "Model Training",
                "Model Evaluation"
            ],
            "project": "Build a Handwritten Digit Recognition Model",
            "resource": "TensorFlow Tutorials",
            "link": "https://www.tensorflow.org/tutorials"
        },

        "python": {
            "priority": "High",
            "topics": [
                "Python Fundamentals",
                "Functions and Modules",
                "Object-Oriented Programming",
                "File Handling",
                "NumPy and Pandas"
            ],
            "project": "Build a Python Data Analysis Application",
            "resource": "Python Official Tutorial",
            "link": "https://docs.python.org/3/tutorial/"
        },

        "java": {
            "priority": "High",
            "topics": [
                "Java Fundamentals",
                "Object-Oriented Programming",
                "Collections Framework",
                "Exception Handling",
                "File Handling"
            ],
            "project": "Build a Student Management System",
            "resource": "Dev.java Tutorials",
            "link": "https://dev.java/learn/"
        },

        "c": {
            "priority": "Medium",
            "topics": [
                "Variables and Data Types",
                "Loops and Functions",
                "Pointers",
                "Arrays and Strings",
                "Structures"
            ],
            "project": "Build a Library Management System",
            "resource": "Programiz C Tutorial",
            "link": "https://www.programiz.com/c-programming"
        },

        "c++": {
            "priority": "Medium",
            "topics": [
                "C++ Fundamentals",
                "Object-Oriented Programming",
                "STL",
                "Pointers and References",
                "Data Structures"
            ],
            "project": "Build a Contact Management System",
            "resource": "Learn C++",
            "link": "https://www.learncpp.com/"
        },

        "sql": {
            "priority": "High",
            "topics": [
                "SQL Queries",
                "Joins",
                "Subqueries",
                "Aggregate Functions",
                "Window Functions"
            ],
            "project": "Build a Student Database Management System",
            "resource": "SQLBolt",
            "link": "https://sqlbolt.com/"
        },

        "javascript": {
            "priority": "Medium",
            "topics": [
                "JavaScript Fundamentals",
                "Functions",
                "DOM Manipulation",
                "ES6 Features",
                "Asynchronous JavaScript"
            ],
            "project": "Build an Interactive Job Application Tracker",
            "resource": "MDN JavaScript Guide",
            "link": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
        },

        "machine learning": {
            "priority": "High",
            "topics": [
                "Supervised Learning",
                "Unsupervised Learning",
                "Regression",
                "Classification",
                "Model Evaluation"
            ],
            "project": "Build a House Price Prediction Model",
            "resource": "Scikit-learn Tutorials",
            "link": "https://scikit-learn.org/stable/tutorial/index.html"
        },

        "scikit-learn": {
            "priority": "High",
            "topics": [
                "Data Preprocessing",
                "Train-Test Split",
                "Classification Algorithms",
                "Regression Algorithms",
                "Model Evaluation"
            ],
            "project": "Build a Customer Churn Prediction Model",
            "resource": "Scikit-learn User Guide",
            "link": "https://scikit-learn.org/stable/user_guide.html"
        },

        "pytorch": {
            "priority": "Medium",
            "topics": [
                "PyTorch Tensors",
                "Autograd",
                "Neural Networks",
                "Model Training",
                "Model Evaluation"
            ],
            "project": "Build an Image Classification Model",
            "resource": "PyTorch Tutorials",
            "link": "https://pytorch.org/tutorials/"
        },

        "xgboost": {
            "priority": "Medium",
            "topics": [
                "Gradient Boosting",
                "Decision Trees",
                "XGBoost Parameters",
                "Model Training",
                "Hyperparameter Tuning"
            ],
            "project": "Build a Loan Approval Prediction Model",
            "resource": "XGBoost Documentation",
            "link": "https://xgboost.readthedocs.io/"
        },

        "numpy": {
            "priority": "Medium",
            "topics": [
                "NumPy Arrays",
                "Array Indexing",
                "Array Operations",
                "Broadcasting",
                "Linear Algebra"
            ],
            "project": "Build a Numerical Data Analysis Tool",
            "resource": "NumPy Learn",
            "link": "https://numpy.org/learn/"
        },

        "pandas": {
            "priority": "High",
            "topics": [
                "Series and DataFrames",
                "Data Cleaning",
                "Filtering and Sorting",
                "Grouping Data",
                "Data Manipulation"
            ],
            "project": "Build a Sales Data Analysis Dashboard",
            "resource": "Pandas Getting Started",
            "link": "https://pandas.pydata.org/docs/getting_started/"
        },

        "matplotlib": {
            "priority": "Medium",
            "topics": [
                "Line Charts",
                "Bar Charts",
                "Histograms",
                "Subplots",
                "Data Visualization"
            ],
            "project": "Build a Data Visualization Dashboard",
            "resource": "Matplotlib Tutorials",
            "link": "https://matplotlib.org/stable/tutorials/"
        },

        "seaborn": {
            "priority": "Medium",
            "topics": [
                "Statistical Visualization",
                "Distribution Plots",
                "Heatmaps",
                "Pair Plots",
                "Correlation Analysis"
            ],
            "project": "Build a Dataset Exploration Dashboard",
            "resource": "Seaborn Tutorial",
            "link": "https://seaborn.pydata.org/tutorial.html"
        },

        "nlp": {
            "priority": "High",
            "topics": [
                "Text Preprocessing",
                "Tokenization",
                "Stemming and Lemmatization",
                "TF-IDF and Word Embeddings",
                "Named Entity Recognition"
            ],
            "project": "Build a Resume Classification System",
            "resource": "Hugging Face NLP Course",
            "link": "https://huggingface.co/learn/nlp-course/"
        },

        "nltk": {
            "priority": "Medium",
            "topics": [
                "Tokenization",
                "Stop Word Removal",
                "Stemming",
                "Lemmatization",
                "POS Tagging"
            ],
            "project": "Build a Text Sentiment Analysis System",
            "resource": "NLTK Book",
            "link": "https://www.nltk.org/book/"
        },

        "spacy": {
            "priority": "Medium",
            "topics": [
                "Text Processing",
                "Linguistic Features",
                "Named Entity Recognition",
                "Dependency Parsing",
                "Custom NLP Pipelines"
            ],
            "project": "Build an Automated Resume Information Extractor",
            "resource": "spaCy Course",
            "link": "https://course.spacy.io/"
        },

        "jupyter notebook": {
            "priority": "Low",
            "topics": [
                "Notebook Cells",
                "Markdown Cells",
                "Python Execution",
                "Data Visualization",
                "Notebook Organization"
            ],
            "project": "Create an Exploratory Data Analysis Notebook",
            "resource": "Jupyter Documentation",
            "link": "https://docs.jupyter.org/"
        },

        "google colab": {
            "priority": "Low",
            "topics": [
                "Notebook Basics",
                "File Upload",
                "GPU Runtime",
                "Installing Libraries",
                "Working with Datasets"
            ],
            "project": "Train a Machine Learning Model in Google Colab",
            "resource": "Google Colab FAQ",
            "link": "https://research.google.com/colaboratory/faq.html"
        },

        "vs code": {
            "priority": "Low",
            "topics": [
                "Python Extensions",
                "Debugging",
                "Terminal Usage",
                "Virtual Environments",
                "Git Integration"
            ],
            "project": "Build and Debug a Python Application",
            "resource": "VS Code Documentation",
            "link": "https://code.visualstudio.com/docs"
        },

        "git": {
            "priority": "Medium",
            "topics": [
                "Git Basics",
                "Commit and Push",
                "Branches",
                "Merge Conflicts",
                "Version Control"
            ],
            "project": "Manage a Machine Learning Project Using Git",
            "resource": "Git Documentation",
            "link": "https://git-scm.com/doc"
        },

        "github": {
            "priority": "Medium",
            "topics": [
                "Repositories",
                "README Files",
                "Pull Requests",
                "Issues",
                "GitHub Projects"
            ],
            "project": "Publish Your AI/ML Project on GitHub",
            "resource": "GitHub Skills",
            "link": "https://skills.github.com/"
        }
    }

    aliases = {
        "natural language processing": "nlp"
    }
    results = {}

    for skill in missing_skills:

        skill = skill.lower().strip()
        skill = aliases.get(skill, skill)

        if skill in recommendations:
            results[skill] = recommendations[skill]

        else:
            results[skill] = {
                "priority": "Medium",
                "topics": [
                    f"{skill.title()} Fundamentals",
                    f"Important Concepts in {skill.title()}",
                    f"Practical Applications of {skill.title()}"
                ],
                "project": f"Build a practical project using {skill.title()}",
                "resource": "Search official documentation",
                "link": "https://www.google.com/"
            }

    return results