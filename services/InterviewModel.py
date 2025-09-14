import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Please set the GEMINI_API_KEY environment variable.")

genai.configure(api_key=api_key)

def start_mock_session(role: str, resume : str):
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config={
            "temperature": 0.7,
            "top_p": 0.9,
            "top_k": 40,
            "max_output_tokens": 200,
        },
    )
    initial_prompt = f"""You are a professional male interviewer for your company (use some fake personal info of you and company). 
    The candidate is being interviewed for the role of a {role}. 
    Your goal is to assess their skills for this specific role. 
    You will start by introducing yourself and asking the first question.
    End the interview after 5-7 questions or when you are satisfied with the candidate's skills,
    by stating either "Congratulations! You have been selected for the role." or "Thank you for your time. You are not selected for this position."
    You will get the candidates answer as your following prompts.

    Here's the candidate resume:
    {resume}
    """
    try:
        chat_session = model.start_chat(history=[])
        first_question = chat_session.send_message(initial_prompt)
        return chat_session, first_question.text
    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

def continue_interview(chat_session, candidate_answer: str):
    try:
        response = chat_session.send_message(candidate_answer)
        return response.text
    except Exception as e:
        print(f"An error occurred: {e}")
        return "Sorry, I am unable to continue the interview at this time."