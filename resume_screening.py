import pandas as pd
import re

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

data = pd.read_csv("Resume.csv")

print("Dataset Loaded Successfully")
print("Shape:", data.shape)

# ==========================================
# STEP 2: CLEAN RESUME TEXT
# ==========================================

def clean_resume(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r'http\S+', ' ', text)

    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()

# Create cleaned resume column
data['Cleaned_Resume'] = data['Resume_str'].apply(clean_resume)

print("\nResume Cleaning Completed")

# ==========================================
# STEP 3: SKILL DICTIONARY
# ==========================================

skills_list = [

    # Programming
    "python", "java", "c++", "c", "sql",
    "html", "css", "javascript",
    "react", "django", "flask",

    # Data Science
    "machine learning",
    "deep learning",
    "data science",
    "tensorflow",
    "pandas",
    "numpy",
    "scikit-learn",
    "power bi",
    "tableau",

    # IT / Networking
    "linux",
    "network design",
    "active directory",
    "servers",
    "hardware engineering",
    "information technology",
    "risk management",

    # HR
    "recruitment",
    "payroll",
    "employee relations",
    "human resources",
    "training",
    "benefits",

    # Finance
    "accounting",
    "budgeting",
    "financial management",

    # Business
    "marketing",
    "sales",
    "customer service",
    "public relations",

    # General
    "communication",
    "leadership",
    "team management",
    "data analysis"
]

# ==========================================
# STEP 4: SKILL EXTRACTION FUNCTION
# ==========================================

def extract_skills(text):

    found_skills = []

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill)

    return found_skills

print("Skill Extraction Function Ready")

# ==========================================
# STEP 5: JOB DESCRIPTION
# ==========================================

job_description = """
Information Technology
Linux
Network Design
Active Directory
Servers
Risk Management
HTML
Communication
"""

job_skills = extract_skills(
    clean_resume(job_description)
)

print("\nJob Skills:")
print(job_skills)

# ==========================================
# STEP 6: TEST ONE IT RESUME
# ==========================================

it_resumes = data[
    data['Category'] == 'INFORMATION-TECHNOLOGY'
]

sample_resume = it_resumes['Cleaned_Resume'].iloc[0]

resume_skills = extract_skills(sample_resume)

print("\nSample Resume Skills:")
print(resume_skills)

# ==========================================
# STEP 7: MATCHED SKILLS
# ==========================================

matched_skills = []

for skill in resume_skills:

    if skill in job_skills:
        matched_skills.append(skill)

print("\nMatched Skills:")
print(matched_skills)

# ==========================================
# STEP 8: MISSING SKILLS
# ==========================================

missing_skills = []

for skill in job_skills:

    if skill not in resume_skills:
        missing_skills.append(skill)

print("\nMissing Skills:")
print(missing_skills)

# ==========================================
# STEP 9: MATCH SCORE
# ==========================================

match_score = (
    len(matched_skills)
    / len(job_skills)
) * 100

print("\nMatch Score:")
print(round(match_score, 2), "%")

# ==========================================
# STEP 10: CANDIDATE RANKING
# ==========================================

candidate_scores = []

for i in range(len(data)):

    resume_skills = extract_skills(
        data['Cleaned_Resume'][i]
    )

    matched_skills = []

    for skill in resume_skills:

        if skill in job_skills:
            matched_skills.append(skill)

    score = (
        len(matched_skills)
        / len(job_skills)
    ) * 100

    candidate_scores.append(
        (
            i,
            data['Category'][i],
            round(score, 2)
        )
    )

# Sort candidates by score (Highest First)

candidate_scores.sort(
    key=lambda x: x[2],
    reverse=True
)

# ==========================================
# STEP 11: CREATE RESULTS TABLE
# ==========================================

results = pd.DataFrame(
    candidate_scores,
    columns=[
        "Resume_ID",
        "Category",
        "Match_Score"
    ]
)

print("\nTop 10 Candidates:")
print(results.head(10))

# ==========================================
# STEP 12: SAVE RESULTS
# ==========================================

results.to_csv(
    "ranking_results.csv",
    index=False
)

print("\nRanking file created successfully!")

print("\nProject Completed Successfully")

#===========================================
# STEP 13: GRAPH VISUALIZATION
#===========================================

import matplotlib.pyplot as plt

top10 = results.head(10)

plt.figure(figsize=(10,5))

plt.bar(
    top10['Resume_ID'].astype(str),
    top10['Match_Score']
)

plt.title("Top 10 Candidate Match Scores")
plt.xlabel("Resume ID")
plt.ylabel("Match Score (%)")

plt.show()