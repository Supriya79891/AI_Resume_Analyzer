import random

def generate_questions(skills):

    questions = []

    templates = [

        "What is {skill} and why is it important?",
        
        "Explain the core concepts of {skill}.",
        
        "How is {skill} used in real-world applications?",
        
        "What are the advantages and limitations of {skill}?",
        
        "Explain a project where you used {skill}.",
        
        "What are common challenges when working with {skill}?",
        
        "How would you optimize performance when using {skill}?",
        
        "Explain the difference between beginner and advanced usage of {skill}.",
        
        "What tools or libraries are commonly used with {skill}?",
        
        "How would you debug an issue related to {skill}?",
        
        "Can you explain a real-world scenario where {skill} solved a problem?",
        
        "What are best practices when implementing {skill} in a project?"
    ]

    for skill in skills:

        selected_questions = random.sample(templates, 5)

        for q in selected_questions:
            questions.append(q.format(skill=skill))

    return questions