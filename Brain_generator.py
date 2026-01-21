from groq import Groq
from dotenv import load_dotenv
import json
import os

load_dotenv()

# --- CONFIG ---
GROQ_API_KEY = os.getenv("GROQ_API")
MODEL_NAME = "llama-3.1-8b-instant"
SAMPLES_FILE = "samples.txt"
OUTPUT_FILE = "brain.json"

def generate_brain(samples : str, OUTPUT_FILE :str):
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

    # --- Initialize Groq client ---
    client = Groq(api_key=GROQ_API_KEY)

    # --- Build Prompt ---
    PROMPT = f"""
    Analyze the following writing samples and generate a writing brain JSON.

    Your output must follow this schema EXACTLY:

    {json.dumps(BRAIN_SCHEMA, indent=2)}

    Writing Samples:
    {samples}

    Return ONLY valid JSON. Do not include any extra text.
    """

    # --- Generate Brain ---
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": PROMPT}],
        temperature=0
    )

    brain_text = response.choices[0].message.content

    # --- Validate JSON ---
    try:
        brain_json = json.loads(brain_text)
    except json.JSONDecodeError as e:
        print("Error: AI returned invalid JSON")
        print(brain_text)
        raise e

    # --- Save Brain ---
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(brain_json, f, indent=2)

    print(f"Brain generated and saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    SAMPLES_FILE = "./samples.txt"
    OUTPUT_FILE = "data/brain.json"
    # Read samples
    # sample = open(SAMPLES_FILE, "r").read()
    with open(SAMPLES_FILE, "r", encoding="utf-8") as f:
        sample = f.read()

    # Generate brain
    brain = generate_brain(sample,OUTPUT_FILE)

