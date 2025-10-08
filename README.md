# AI Code Helper

A lightweight Streamlit app that uses Google's Gemini to help you fix, improve, and optimize Python code.

## Features
- **Fix**: Detects and repairs syntax/runtime issues.
- **Improve**: Refactors for readability and best practices.
- **Optimize**: Suggests performance and memory optimizations.

## Project Structure
- `main.py` — Streamlit UI (action select + code input).
- `helper.py` — LLM client wrapper and action handlers.
- `utils/prompts.py` — Prompt templates for each action.
- `.env` — Environment variables (not committed).

## Requirements
- Python 3.10+
- Google Gemini API key

Python packages (install via pip):
- `streamlit`
- `google-genai`
- `python-dotenv`

## Setup
1. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
2. **Install dependencies**:
   ```bash
   pip install streamlit google-genai python-dotenv
   ```
3. **Set environment variables**:
   - Create a file named `.env` in the project root (`ai-code-helper/`) with:
     ```env
     GEMINI_API_KEY=your_api_key_here
     ```
   - The key is read in `helper.py` via `python-dotenv`.

## Run the App
```bash
streamlit run main.py
```
The app will open in your browser (typically at http://localhost:8501).

## Usage
1. Paste your Python code into the editor.
2. Choose an action: **Fix**, **Improve**, or **Optimize**.
3. Click **Generate** to get AI-assisted results and brief explanations.

## Notes
- The app uses `google-genai` (`from google import genai`) with the `gemini-2.5-flash` model.
- Ensure your API key has access to the Gemini API and is valid/billable as required.

## Troubleshooting
- **Invalid API key / Permission denied**: Re-check `GEMINI_API_KEY` in `.env` and restart the app after changes.
- **ModuleNotFoundError: google.genai**: Make sure `google-genai` is installed in the active environment.
- **Streamlit not found**: `pip install streamlit` and re-run.

## License
Add your preferred license here (e.g., MIT).
