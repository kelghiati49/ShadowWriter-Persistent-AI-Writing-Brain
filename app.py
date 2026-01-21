import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from brain_update import update_brain
import json
import os

load_dotenv()

# =======================
# CONFIG
# =======================
GROQ_API_KEY = os.getenv("GROQ_API")       # Put your Groq API key here
MODEL_NAME = "llama-3.1-8b-instant" 
BRAIN_FILE = "data/brain.json"

client = Groq(api_key=GROQ_API_KEY)

# ======================
# Load Brain
# ======================
def load_brain():
    with open(BRAIN_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# =======================
# System Prompt
# =======================
def create_system_prompt(brain):
    return f"""
    You are an AI writer. Follow the WRITING_BRAIN below exactly.

    Voice: {brain['voice']}
    Style rules: {brain['style_rules']}
    Formatting: {brain['formatting']}
    Vocabulary: {brain['vocabulary']}
    Structure patterns: {brain['structure_patterns']}
    Mistakes to avoid: {brain['mistakes_to_avoid']}
    Languages: {brain['language']}
    Gold examples: {brain['gold_examples']}

    Generate content consistent with this brain. Never break style rules.
    """

# =======================
# Generate Text
# =======================
def generate_text(user_prompt):
    brain = load_brain()
    system_prompt = create_system_prompt(brain)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.6
    )

    return response.choices[0].message.content

# =======================
# STREAMLIT UI
# =======================
st.set_page_config(page_title="AI Writer Brain", page_icon="🧠")
st.title("🧠 AI Writer with Persistent Brain")

user_prompt = st.text_area("Enter writing instructions:")

if st.button("Generate"):
    if user_prompt.strip():
        output = generate_text(user_prompt)
        st.session_state["last_output"] = output

        st.subheader("AI Output")
        st.write(output)
# ======================
# Brain Update Section
# ======================
if "last_output" in st.session_state:

    st.write("---")
    st.subheader("Brain Training")

    option = st.radio(
        "Do you want to update the brain with this output?",
        ["No", "Add AI Output", "Add New Sample"]
    )

    if option == "Add AI Output":
        if st.button("Confirm Brain Update"):
            updated = update_brain(st.session_state["last_output"])
            st.success("🧠 Brain updated with AI output successfully!")

    if option == "Add New Sample":
        sample = st.text_area("Paste your writing sample here")

        if st.button("Confirm Brain Update with Sample"):
            if sample.strip():
                updated = update_brain(sample)
                st.success("🧠 Brain updated with your sample successfully!")
            else:
                st.warning("Please paste a sample first.")