🛡️ Phishing Website Detection using Machine Learning
📌 Project Overview

Phishing attacks are one of the most common cybersecurity threats today, where attackers trick users into revealing sensitive information such as usernames, passwords, and credit card details by creating fake websites.
This project aims to detect phishing websites using machine learning techniques by analyzing website-related features and classifying them as phishing or legitimate.

The system follows a complete end-to-end ML pipeline, starting from data ingestion to model training and evaluation, making it suitable for real-world deployment and learning purposes.

❓ Problem Statement

Phishing websites closely resemble legitimate websites, making it difficult for users to identify them manually. Traditional rule-based detection systems often fail to detect new and evolving phishing patterns.

Objective:
To build a machine learning–based system that can automatically detect phishing websites with high accuracy using extracted features and structured data.

🎯 Solution Approach

This project solves the problem by:

Collecting phishing-related data

Preprocessing and validating the dataset

Training machine learning models

Evaluating model performance

Building a reusable and modular ML pipeline

🏗️ Project Architecture

The project is structured using industry-standard ML pipeline architecture.

phishing-classifier/
│
├── app.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── pipeline/
│   │   └── train_pipeline.py
│   │
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_validation.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── data_access/
│   │   └── phising_data.py
│   │
│   ├── database_connect/
│   │   └── mongo_operation.py
│   │
│   └── utils/
│
└── upload_data_to_db/
    └── phishing_dataset.csv

🔄 Workflow

Data Ingestion

Dataset is read from a local directory or MongoDB

Data is split into training and testing sets

Data Validation

Checks schema, missing values, and data consistency

Data Transformation

Feature scaling and preprocessing

Data prepared for model training

Model Training

Machine learning models are trained on processed data

Best-performing model is selected

Model Evaluation

Performance metrics like accuracy are calculated

🧠 Machine Learning Techniques Used

Supervised Learning

Classification Algorithms (example: Logistic Regression, Random Forest, etc.)

Feature scaling and preprocessing

Train-test split strategy

🗄️ Database Used

MongoDB

Used for storing and retrieving datasets

Custom database connection module implemented

Supports scalable data storage

🛠️ Technologies & Tools

Python

Scikit-learn

Pandas

NumPy

MongoDB

PyMongo

VS Code

Git & GitHub

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/phishing-classifier.git
cd phishing-classifier

2️⃣ Create and activate virtual environment
conda create -n phishfiner python=3.10
conda activate phishfiner

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the application
python app.py

✅ Key Features

Modular and scalable ML pipeline

Clean and maintainable code structure

Custom MongoDB integration

Offline training and prediction

Industry-standard project layout

📊 Use Cases

Cybersecurity applications

Fraud detection systems

Web security tools

Academic and learning projects

🚀 Future Improvements

Deploy the model using Flask/FastAPI

Add real-time URL feature extraction

Improve model accuracy with ensemble methods

Integrate CI/CD pipeline

👨‍💻 Author

Chaitanya Khairnar
Aspiring Data Scientist | Machine Learning Enthusiast

⭐ Conclusion

This project demonstrates a complete machine learning lifecycle applied to a real-world cybersecurity problem. It highlights best practices in data handling, model training, and project structuring, making it suitable for both learning and production-level extensions.
