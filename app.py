import os

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

from context import PROFILE_SUMMARY, TWIN_SYSTEM_PROMPT
from styles import CSS, EXAMPLES, JS
from tools import handle_tool_calls, tools

load_dotenv(override=True)

MODEL_NAME = "gemini-3.5-flash-lite"
api_key = os.getenv("GOOGLE_API_KEY", "").strip()
openai = (
    OpenAI(
        api_key=api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    if api_key
    else None
)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def local_fallback(message):
    question = message.lower()

    if not api_key:
        intro = "The AI API key is not configured, so I am answering from the local profile data."
    else:
        intro = "The AI service is temporarily unavailable, so I am answering from the local profile data."

    if any(word in question for word in ("background", "about you", "who are you", "education", "experience")):
        answer = PROFILE_SUMMARY
    elif any(word in question for word in ("skill", "technology", "project", "interest")):
        answer = PROFILE_SUMMARY
    elif any(word in question for word in ("contact", "email", "get in touch", "reach")):
        answer = "Please add Pushover credentials to `.env` if you want the app to record visitor contact details."
    else:
        answer = "Please ask about the profile's background, education, skills, projects, or interests."

    return f"{intro}\n\n{answer}"


def chat(message, history):
    if not openai:
        return local_fallback(message)

    messages = system + history + [{"role": "user", "content": message}]

    try:
        response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
        while response.choices[0].finish_reason == "tool_calls":
            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls
            results = handle_tool_calls(tool_calls)
            messages.append(response_message)
            messages.extend(results)
            response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
        return response.choices[0].message.content
    except Exception as exc:
        print(f"OpenAI request failed: {exc}", flush=True)
        return local_fallback(message)


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="Digital Twin",
        description="Talk to my AI twin about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
