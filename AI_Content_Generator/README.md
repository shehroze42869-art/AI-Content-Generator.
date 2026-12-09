# AI Content Generator

A beginner-friendly Generative AI mini project based on **Project 7: Content Generator with Reusable Prompt Templates** in the supplied assignment reference.

## Features
- Generate blog posts, Instagram captions, and professional emails.
- Choose a writing tone and length.
- Uses a reusable Python prompt-building function.
- Displays generated content and lets the user download it as a text file.

## Requirements
- Python 3.10 or newer
- A Gemini API key from Google AI Studio: https://aistudio.google.com/apikey

## Setup (Windows / VS Code)

1. Extract this folder and open it in VS Code.
2. Open the terminal in the project folder.
3. Create and activate a virtual environment (recommended):

   ```powershell
   py -m venv .venv
   .venv\\Scripts\\activate
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Copy `.env.example` and rename the copy to `.env`.
6. Open `.env` and replace the placeholder with your own Gemini API key. Keep this key private and do not upload `.env` to GitHub.
7. Run the app:

   ```powershell
   streamlit run app.py
   ```

The app should open in your browser. If it does not, use the local URL printed in the terminal.

## How it works

The user chooses a content type, enters a topic, and selects a tone and length. The `build_prompt()` function combines those choices into a reusable prompt template. The Gemini model generates the requested text, which Streamlit displays and makes available for download.

## Important

The app requires an internet connection and a valid Gemini API key. API availability and usage limits depend on your Google AI Studio account. Never publish your API key.
