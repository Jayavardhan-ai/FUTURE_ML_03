# FUTURE_ML_03
# AI-Powered Resume Screening System

## Overview

The AI-Powered Resume Screening System is a Machine Learning and NLP-based project developed as part of the **Future Interns Machine Learning Internship – Task 3**.

This project automates the resume screening process by extracting skills from resumes, matching them with job requirements, calculating candidate match scores, identifying skill gaps, and ranking candidates based on their suitability for a role.

---

# Features

* Resume text cleaning and preprocessing
* Skill extraction from resumes
* Job description skill extraction
* Resume-to-job skill matching
* Skill gap identification
* Candidate match score calculation
* Candidate ranking system
* Ranking report generation in CSV format

---

# Technologies Used

* Python
* Pandas
* Regular Expressions (Regex)
* Matplotlib
* NLP Concepts

---

# Dataset

The dataset used in this project was obtained from Kaggle.

Dataset Source:

https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset

The dataset contains resumes from multiple professional domains such as:

* Information Technology
* HR
* Finance
* Healthcare
* Banking
* Sales
* Engineering
* Aviation
* Business Development
* And more

Total Records:

```text
2484 Resumes
24 Categories
```

---

# Project Workflow

## 1. Data Loading

The resume dataset is loaded using Pandas.

## 2. Resume Cleaning

Resume text is cleaned by:

* Converting text to lowercase
* Removing URLs
* Removing special characters
* Removing unnecessary spaces

## 3. Skill Extraction

A predefined skill dictionary is used to identify skills present in resumes.

Example:

* Python
* SQL
* Linux
* Active Directory
* Machine Learning
* HTML
* Risk Management

## 4. Job Description Analysis

The system extracts required skills from a given job description.

## 5. Skill Matching

Resume skills are compared with job requirements.

## 6. Skill Gap Identification

Missing skills are identified automatically.

## 7. Match Score Calculation

Match Score Formula:

```text
Match Score = (Matched Skills / Required Skills) × 100
```

## 8. Candidate Ranking

Candidates are ranked based on their match scores.

## 9. Result Export

Ranking results are exported to:

```text
ranking_results.csv
```

---

# Sample Output

Job Skills:

```text
Linux
HTML
Network Design
Active Directory
Servers
Risk Management
Communication
```

Match Score:

```text
100%
```

Top Candidate:

```text
Resume ID: 217
Category: INFORMATION-TECHNOLOGY
Score: 100%
```

---

# Project Structure

```text
FUTURE_ML_03/
│
├── resume_screening.py
├── ranking_results.csv
├── requirements.txt
└── README.md
```

---

# Installation

Install required libraries:

```bash
pip install pandas matplotlib numpy
```

---

# Run Project

```bash
python resume_screening.py
```

---

# Learning Outcomes

Through this project, I learned:

* Resume Parsing
* Natural Language Processing (NLP)
* Skill Extraction Techniques
* Job Matching Systems
* Candidate Ranking Algorithms
* Data Preprocessing
* Feature Engineering
* ATS (Applicant Tracking System) Concepts

---

# Future Improvements

* Dynamic skill extraction using NLP libraries
* Resume PDF parsing support
* Web-based ATS interface using Flask
* Semantic similarity matching using Machine Learning
* Advanced ranking using TF-IDF and Cosine Similarity

---

# Internship Information

This project was developed under the **Future Interns Machine Learning Internship Program** as Task 3:

**AI-Powered Resume Screening System**

---

# Author

**Jayavardhan**

B.Tech CSE Student

Machine Learning Intern – Future Interns
