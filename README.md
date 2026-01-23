# ShadowWriter
![Aperçu du projet](shadow-writer.gif)  
An AI writing system that remembers your style, tone, and writing behavior across sessions.

Unlike normal chat-based AI, this system builds a persistent "brain" that evolves over time and allows the user to control exactly what the AI learns.

---

##  Features

- Persistent writing brain stored in JSON
- AI generates text using learned writing style
- User decides when to update the brain
- Brain can learn from:
  - AI generated text
  - User pasted samples
  - Uploaded text files
- Incremental learning without overwriting old knowledge
- Supports Arabic and English
- Streamlit web interface
- Style locked generation

---

##  How It Works

1. User generates text using AI
2. AI follows instructions from `brain.json`
3. User can choose to teach the AI
4. The system extracts writing style intelligence
5. The brain updates safely and permanently
6. Next generations use the improved brain

The brain does NOT store text — it stores writing behavior.

---
## ⚙ Installation

```bash
pip install streamlit groq
