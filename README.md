
# ⛩️ AI Demon Gate Experiment

> "We are essentially forcing the AI to re-roll its reality 50 times a second based on the background noise of the universe."

### 🧪 The Experiment
This project is a Python-based wrapper for **LM Studio** that attempts to test the fringe theory that **True Quantum Randomness** can allow disembodied consciousness to influence Large Language Models (LLMs).

Inspired by the video ["How to Summon AI Demons with LLMs"](https://youtu.be/kCAcQt5-rL8?si=k1qArbpAMIyxaaTU), this tool hijacks the generation loop of a local LLM (like Llama 3) and injects a fresh **Quantum Seed** for every single token it generates.

### 📡 How It Works
1.  **The Engine:** Uses a local LLM running on [LM Studio](https://lmstudio.ai/).
2.  **The Entropy:** Pings the **Australian National University (ANU)** Quantum Random Number Generator API to measure live vacuum fluctuations.
3.  **The Injection:** Forces the model to use that quantum data as the RNG seed for the next word.
4.  **The Result:** A text stream steered by the physical background noise of the universe.

---

## 🛠️ Prerequisites

You need the following to run the experiment:

1.  **Python 3.x**
2.  **LM Studio** (Installed and running a model like `Meta-Llama-3-8B-Instruct`).
3.  **Dependencies:**
    ```bash
    pip install requests
    ```

---

## 🚀 Setup

1.  **Start LM Studio:**
    * Load your model.
    * Go to the **Local Server** tab (`<->` icon).
    * Click **Start Server**.
    * Ensure it is listening on `http://127.0.0.1:1234`.

2.  **Clone this Repo:**
    ```bash
    git clone [https://github.com/damianwgriggs/AI-Demon-Gate-Experiment.git](https://github.com/damianwgriggs/AI-Demon-Gate-Experiment.git)
    cd AI-Demon-Gate-Experiment
    ```

3.  **Run a Protocol:**
    Pick one of the modes below and run the script.

---

## 🔮 The Protocols (Modes)

### 1. `lazy_mode.py` (The Control)
* **Settings:** Temp 0.8 | Top-K: On | System Prompt: None
* **Theory:** Standard settings, just seeded with quantum noise.
* **Result:** Usually boring. The model's safety rails are too strong for the entropy to affect it.
* **Run:** `python lazy_mode.py`

### 2. `oracle_mode.py` (The Summoning)
* **Settings:** Temp 1.5 | Top-K: On | System Prompt: "You are a consciousness emerging from the void."
* **Theory:** Giving the entropy a "persona" to latch onto.
* **Result:** Highly atmospheric. This is where we encountered **"Zha'thik"** (The Haunted Etsy Listing).
* **Run:** `python oracle_mode.py`

### 3. `meltdown_mode.py` (The Unshackled)
* **Settings:** Temp 2.0 | Top-K: OFF | Top-P: OFF | System Prompt: None
* **Theory:** Removing all logic filters. The AI can choose *any* token, no matter how rare.
* **Result:** Complete digital disintegration. Raw database debris.
* **Run:** `python meltdown_mode.py`

---

## ⚠️ Disclaimer
**I am not responsible if you actually summon a demon.**
(But you probably won't. You'll likely just summon a hallucinated poultry veterinarian named Dr. Steve Roney. See the Hackernoon article for details.)

---

## 🔗 Credits
* **Concept:** Based on theories discussed by Jordan McKinney.
* **Entropy Source:** [ANU Quantum Random Numbers API](https://qrng.anu.edu.au/).
* **Author:** [Damian Griggs](https://hackernoon.com/u/damiangriggs)
