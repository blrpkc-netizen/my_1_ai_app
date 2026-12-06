
import os
import streamlit as st
from groq import Groq

# Easy settings to change
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="centered"
)

# App heading
st.title("🤖 " + APP_TITLE)
st.write("Your personal AI assistant. Choose a task and let AI help you!")

# Choose AI task
task = st.selectbox(
    "What would you like AI to do?",
    ["Summarize", "Translate", "Write"]
)

# Text input
user_text = st.text_area(
    "Enter your text here:",
    placeholder="Type or paste your text...",
    height=180
)

# Go button
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        # Get API key securely from environment
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "AI connection is not configured yet. "
                "Please add your Groq API key in Render settings."
            )

        else:
            try:
                client = Groq(api_key=api_key)

                # Instructions for each task
                if task == "Summarize":
                    instruction = (
                        "Summarize the following text in simple "
                        "English. Keep the important points."
                    )

                elif task == "Translate":
                    instruction = (
                        "Translate the following text into Hindi. "
                        "Keep the meaning accurate."
                    )

                else:
                    instruction = (
                        "Write a short, clear and professional "
                        "email or message based on the following "
                        "text."
                    )

                # Send request to Groq AI
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "user",
                            "content": instruction + "\n\n" + user_text
                        }
                    ]
                )

                # Display AI answer
                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Sorry, something went wrong while "
                    "connecting to AI. Please try again."
                )
