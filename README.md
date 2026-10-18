# StudySprint

StudySprint is a Streamlit app (shown in the UI as **Study Parse**) that helps you study a topic: search Wikipedia, read a short summary, then take a multiple-choice quiz generated on your machine with Ollama.

## Features

- Search Wikipedia by topic
- Pick the correct page when several titles match
- Read a short overview of the selected page
- Generate a 5-question multiple-choice quiz with a local LLM (`phi3`)
- Submit answers and see a results table

## Requirements

- **Python 3.10+**
- **[Ollama](https://ollama.com)** installed and running
- **Ollama model:** `phi3`
- **Internet** for Wikipedia search and summaries
- Python packages (see `requirements.txt`):
  - `streamlit`
  - `wikipedia-api`
  - `ollama`
  - `wikipedia`
  - `re`

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/1f1a2010/Study_Parse.git
   cd Study_Parse
   ```

2. Create and activate a virtual environment.

   Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install Python packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Install [Ollama](https://ollama.com/download) if it is not already installed, then start it.

5. Download the quiz model:

   ```bash
   ollama pull phi3
   ```

## Run

From the project folder, with the virtual environment active:

```bash
streamlit run stream.py
```

Streamlit will print a local URL (usually `http://localhost:8501`). Open it in your browser.

Optional: confirm Ollama works with the small test script:

```bash
python practise.py
```

## Usage

1. On the search screen, enter a topic (for example `Mercury`) and click **Submit**.
2. Choose the Wikipedia title that matches what you meant, then click **Generate**.
3. Wait for the summary. Use **View summary** to open the overview again, or **Back** to search a different topic.
4. Wait for the quiz to generate (Ollama). Answer each question.
5. Click **Submit answer** to see your results.
6. Click **Back TO Menu** to start over with a new topic.

If the quiz cannot be generated or fails validation, you may see a warning. Try another topic or generate again.

## Project structure

```
Study_Parse/
├── stream.py          # Streamlit UI and session flow
├── functions.py       # Wikipedia search/summary, Ollama quiz, parsing
├── validator.py       # Quiz quality checks before display
└── requirements.txt   # Pip install list
```

## Notes

- Wikipedia calls need a network connection.
- Quiz generation runs locally through Ollama; the first `phi3` request can take a while.
- Keep the Ollama app (or `ollama serve`) running while you use the quiz.
