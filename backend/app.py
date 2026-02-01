import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai
import subprocess

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize model
if "model" not in st.session_state:
    st.session_state.model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit page setup
st.set_page_config(page_title="Agentic AI Chatbot", layout="centered")
st.title("🤖 Agentic AI Chatbot - Code Generation & Execution")

# Initialize messages history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask me to generate Python code or run a task...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    prompt = f"""
You are an autonomous AI agent.
Generate a Python script for the following request:
{user_input}
Only return valid Python code. Do not explain.
"""

    response = st.session_state.model.generate_content(prompt)
    code = response.text.strip()

    # Save code
    os.makedirs("workspace", exist_ok=True)
    filepath = os.path.join("workspace", "generated_script.py")
    with open(filepath, "w") as f:
        f.write(code)

    # Execute code
    try:
        output = subprocess.check_output(
            ["python", filepath],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=10
        )
    except subprocess.CalledProcessError as e:
        output = f"Execution Error:\n{e.output}"
    except subprocess.TimeoutExpired:
        output = "Execution timed out."


