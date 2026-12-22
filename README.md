# 📚 AI Research Paper Assistant

A web app that helps you understand research papers faster using Google Gemini.

## Features
- Upload a research paper as a PDF
- View the extracted text and page count
- Generate an AI summary (objective, method, results, limitations)
- Ask questions about the paper

## Built With
Python, Streamlit, Google Gemini API, pypdf, python-dotenv

## How to Run
1. Clone the repository
   ```
   git clone https://github.com/balususrikeerthi07-cmd/AI-Research-Paper-Assistant.git
   cd AI-Research-Paper-Assistant
   ```
2. Install the libraries
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file with your Gemini API key
   ```
   GEMINI_API_KEY=your_key_here
   ```
4. Start the app
   ```
   streamlit run app.py
   ```

## Limitations
- Scanned or image-only PDFs may not work
- AI answers can be wrong, so check them against the paper
