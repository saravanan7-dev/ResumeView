import os
from dotenv import load_dotenv
import google.generativeai as genai

def start_resume_review_chat():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("API key not found. Please set the GOOGLE_API_KEY environment variable.")

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config={
            "temperature": 1,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 600,
            "response_mime_type": "text/plain",
        },
    )
    chat_history = [
        {
            "role": "user",
            "parts": [
                {
                    "text": """You are an expert resume reviewer. Please analyze this resume and provide structured, actionable feedback:
                                1. Content clarity and impact
                                2. Skills presentation
                                3. Experience descriptions
                                4. Improvements for the role Software Developer

                            Resume:
                            SARAVANAN P
    • saravananp.dev@gmail.com • github.com/ saravanan7 -dev • linkedin.com/in/saravanan -periyasamy -dev SUMMARY
    Computer Science and Engineering undergraduate (3rd year) with a strong passion for web development and Generative AI. Proficient in modern front -end frameworks like React, with foundational experience in backend technologies such as Spring Boot and Node.j s. Enthusiastic about building scalable applications and exploring AI -driven solutions . SKILLS
    Languages : C++, Java, JavaScript, MySQL
    Technologies &Tools: React, Spring Boot, Generative AI , Version Control System (GIT), AWS, Selenium
    PROJECTS
    Leetcode AI Buddy | Generative AI , Google Gemini | view code 🔗 Jan 2025 ● Developed a Chrome extension for Leet Code, integrating the Gemini Generative AI API to deliver real-time hints and code optimization suggestions based on user -written code.
    ● Enhanced problem -solving efficiency , enabling users to receive AI -driven step -by-step guidance seamlessly within the LeetCode interface.
    Intershala Automatio n | Node.js, Selenium | view code 🔗 Dec 2024
    ● Developed an automation software that automatically applies to all available internships listed on the Internshala platform.
    ● Implemented the solution using Node.js and Selenium , enabling time -efficient submission .
    FitTrack | React, Spring Boot, MySQL | view code 🔗 Aug 2024 ● Built a full -stack web application with CRUD operations for managing workouts, including features like an admin dashboard and JWT authentication for secure user access .
    ● Utilized React for the frontend, Spring Boot for the backend, and MySQL as databas e.
    ACHIEVEMENTS
    Tech Spectrum Hackathon 2024 — First Prize Oct 2024
    Organized by Ericsson and SRM IST, Trichy
    ● Developed an IoT -based solution for smart traffic control and emergency traffic management for ambulances.
    ● Outperformed 120 teams in the online round and secured first place among the 20 finalist s. EDUCATION
    Sri Krishna College of Engineering and Technology, Coimbatore Sep 2022 - Present
    Computer Science and Engineering | CGPA: 8.37
    CERTIFICATIONS
    Infosys Springboard : React JS, Spring ORM, Java
    AWS Academy Graduate: AWS Academy Cloud Foundations"""
                },
            ],
        },
        {
            "role": "model",
            "parts": [
                {
                    "text": """Analysis Results

    Resume Review for Saravanan P
    This resume shows promise but needs significant improvements to be competitive for software developer roles.
    1. Content Clarity and Impact:
    Summary: Too generic. Instead of stating obvious passions, highlight a unique selling proposition (USP). Quantify achievements where possible. For example, instead of "Enthusiastic about building scalable applications," try "Developed and deployed [number] applications, improving [metric, e.g., user engagement by X%]".
    Skills: Categorize skills more effectively (e.g., Programming Languages, Frontend Frameworks, Backend Frameworks, Databases, Cloud, Testing). The current list is disorganized. Avoid vague terms like "Generative AI." Specify which generative AI models/APIs you've used (e.g., "OpenAI's GPT-3," "Google's Gemini API").
    Projects: The descriptions are functional but lack impact. Focus on quantifiable results and the challenges you overcame. For example, instead of "Enhanced problem-solving efficiency," quantify the improvement (e.g., "Reduced problem-solving time by 20%"). Use stronger action verbs. Also, providing direct links instead of "view code 🔗" is preferred.
    Achievements: The Tech Spectrum Hackathon achievement is well-described. However, consider adding other relevant achievements (e.g., academic honors, contributions to open-source projects).
    Overall Structure: The resume lacks a strong narrative. The information is presented in a scattered manner. A stronger opening statement followed by a structured presentation of experience would significantly improve its impact.
    2. Skills Presentation:
    Specificity: Replace vague terms with precise skills. Instead of "Version Control System (GIT)," write "Git (branching, merging, pull requests)". Instead of "AWS," specify services used (e.g., "AWS Lambda," "Amazon S3").
    Organization: Categorize skills logically, separating languages from frameworks and tools. Consider a skills matrix for a more visual representation.
    Relevance: Ensure all listed skills are relevant to the target software developer roles.
    3. Experience Descriptions (Projects):
    Focus on Results: Quantify your accomplishments whenever possible. Use numbers to show the impact of your work.
    Action Verbs: Start each bullet point with a strong action verb (e.g., "Developed," "Implemented," "Optimized," "Integrated").
    STAR Method: Use the STAR method (Situation, Task, Action, Result) to structure your project descriptions, providing context and highlighting your contributions effectively.
    Technical Depth: Add more technical details about your projects. For example, mention specific libraries, frameworks, or design patterns used.
    4. Improvements for Software Developer:
    Stronger Opening: Create a compelling summary that highlights your most relevant skills and achievements. Consider a professional headline or a brief career objective.
    Tailor to Roles: Customize the resume for each specific job application. Highlight the skills and experiences most relevant to the job description.
    Quantifiable Results: Always quantify your accomplishments with numbers and metrics whenever possible.
    GitHub Portfolio: Ensure your GitHub profile is well-maintained and showcases high-quality code. Consider adding a README file with detailed project descriptions.
    LinkedIn Profile: Optimize your LinkedIn profile to reflect your skills and experience accurately.
    Consistent Formatting: Use consistent formatting throughout the resume, making it visually appealing and easy to read.
    Proofread Carefully: Ensure the resume is free of grammatical errors and typos.
    Actionable Steps:
    Rewrite the Summary: Focus on a unique selling proposition and quantify achievements.
    Reorganize Skills: Categorize and specify your skills, avoiding vague terms.
    Enhance Project Descriptions: Use the STAR method, add quantifiable results, and include more technical details.
    Strengthen GitHub and LinkedIn: Ensure your online presence reflects your skills and experience.
    Proofread and Refine: Carefully review the entire resume for errors and inconsistencies.
    By implementing these improvements, Saravanan can significantly enhance the impact of his resume and increase his chances of securing interviews for software developer positions."""
                },
            ],
        },
    ]
    try:
        chat_session = model.start_chat(history=chat_history)
        return chat_session
    except Exception as e:
        print(f"An error occurred: {e}")
        return None