import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

# Get API key from .env
API_KEY = os.getenv("GROQ_API_KEY")

# Check API key
if not API_KEY:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

# Connect to Groq
client = Groq(api_key=API_KEY)


# --------------------------------------------------
# Project Title and Description
# --------------------------------------------------

st.title("🤖 Prompt Engineering Arena")

st.write(
    "Build an AI-powered Prompt Engineering Arena using "
    "different prompting techniques. Enter a topic and "
    "compare how different prompts affect AI responses."
)

st.divider()


# --------------------------------------------------
# Text Input
# --------------------------------------------------

topic = st.text_input(
    "Enter a topic:",
    placeholder="Example: Artificial Intelligence"
)


# --------------------------------------------------
# Prompting Techniques Dictionary
# --------------------------------------------------

prompts = {

    "👨‍🏫 Teacher Prompt":
        f"""Explain the topic '{topic}' like a teacher.
        Give a clear educational explanation.
        Use simple examples and important points.
        Make the explanation suitable for a student.""",

    "🎓 Grade 5 Prompt":
        f"""Explain the topic '{topic}' to a Grade 5 student.
        Use very simple English.
        Avoid difficult technical words.
        Give simple real-life examples.""",

    "🔬 Scientist Prompt":
        f"""Explain the topic '{topic}' like a scientist.
        Give a technical and detailed explanation.
        Include important scientific concepts,
        terminology, facts and examples.""",

    "📖 Storytelling Prompt":
        f"""Explain the topic '{topic}' through a short story.
        Use characters, events and a simple narrative
        to make the concept interesting and easy to understand.""",

    "🎤 Interview Prompt":
        f"""Explain the topic '{topic}' in an interview format.
        Create questions and answers between an interviewer
        and an expert.
        Keep the answers informative and clear."""
}


# --------------------------------------------------
# Function to Generate AI Response
# --------------------------------------------------

def generate_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content


# --------------------------------------------------
# Generate Response Button
# --------------------------------------------------

if st.button("🚀 Generate Responses"):

    # Check if topic is empty
    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic first.")

    else:

        st.success(
            f"Generating responses for: **{topic}**"
        )

        # Generate all responses
        for technique, prompt in prompts.items():

            st.subheader(technique)

            with st.spinner(
                f"Generating {technique}..."
            ):

                try:

                    answer = generate_response(prompt)

                    st.write(answer)

                except Exception as e:

                    st.error(
                        f"Error generating response: {e}"
                    )

            st.divider()