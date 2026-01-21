from groq import Groq
from dotenv import load_dotenv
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

# =========================
# Load / Save Brain
# =========================
def load_brain():
    with open(BRAIN_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_brain(brain):
    with open(BRAIN_FILE, "w", encoding="utf-8") as f:
        json.dump(brain, f, ensure_ascii=False, indent=2)

# =========================
# Merge Logic
# =========================
def merge_brain(old, new):
    for key in new:
        if isinstance(old.get(key), list):
            for item in new[key]:
                if item not in old[key]:
                    old[key].append(item)
        elif isinstance(old.get(key), dict):
            old[key].update(new[key])
        else:
            old[key] = new[key]
    return old

# =========================
# Update Brain
# =========================
def update_brain(new_text):

    brain = load_brain()
 # --- Brain Schema ---
    BRAIN_SCHEMA = {
        "voice": {
            "tone": "",
            "sentence_length": "",
            "formality": "",
            "personality": ""
        },
        "style_rules": [],
        "formatting": {
            "paragraph_length": "",
            "headline_style": "",
            "bullet_style": ""
        },
        "vocabulary": {
            "complexity": "",
            "preferred_words": [],
            "banned_words": []
        },
        "structure_patterns": [],
        "mistakes_to_avoid": [],
        "language":[],
        "gold_examples": []
    }    

    # --- Build Prompt ---
    PROMPT = f"""
    Analyze the following writing samples and generate a writing brain JSON.

    Your output must follow this schema EXACTLY:

    {json.dumps(BRAIN_SCHEMA, indent=2)}

    Writing Samples:
    {new_text}

    Return ONLY valid JSON. Do not include any extra text.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": PROMPT}],
        temperature=0
    )

    extracted = json.loads(response.choices[0].message.content)

    updated_brain = merge_brain(brain, extracted)
    save_brain(updated_brain)

    return updated_brain
