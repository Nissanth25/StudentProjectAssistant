# AI Final Year Project Mentor

AI Final Year Project Mentor is a Flask web application that turns a project title, domain, and description into a complete academic project package.

## Features

- Project input form for title, domain, and description
- AI-assisted project analysis
- IEEE SRS generation
- UML descriptions and PlantUML code
- Technology recommendations
- 12-week timeline generation
- Abstract, synopsis, report outline, and PPT outline
- 20 viva questions with answers
- PDF export using ReportLab
- SQLite storage for generated submissions

## Folder Structure

```text
project/
├── static/
│   ├── css/
│   ├── js/
├── templates/
│   ├── index.html
│   ├── result.html
├── app.py
├── ai_generator.py
├── pdf_generator.py
├── database.db
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set your Gemini API key if you want live AI generation:

```bash
set GEMINI_API_KEY=your_api_key_here
```

4. Run the application:

```bash
python app.py
```

5. Open the local Flask URL shown in the terminal.

## Notes

- If no Gemini API key is configured, the app uses a structured fallback generator so the application still works.
- The SQLite database is created automatically on first run.
- Generated reports can be downloaded as PDF from the results page.