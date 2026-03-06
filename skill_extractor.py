import re

skills_db = [

# Programming Languages
"python","java","c","c++","javascript","typescript","go","ruby",

# Data Science / AI
"machine learning","deep learning","nlp","data science",
"pandas","numpy","scikit-learn","tensorflow","pytorch",

# Data Visualization
"power bi","tableau","matplotlib","seaborn",

# Databases
"sql","mysql","postgresql","mongodb","sqlite",

# Web Development
"html","css","react","nodejs","express","django","flask",

# Cloud / DevOps
"aws","docker","kubernetes","linux","git","github",

# Engineering / Industrial
"plc operation","plc monitoring",
"industrial safety",
"equipment handling",
"sensors","actuators","field devices",

# Electronics / Simulation
"matlab","multisim",

# Programming Basics
"c programming",

# Office Tools
"ms office","word","excel","powerpoint","outlook"

]

def extract_skills(text):

    text = text.lower()
    found_skills = []

    for skill in skills_db:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found_skills.append(skill)

    return list(set(found_skills))