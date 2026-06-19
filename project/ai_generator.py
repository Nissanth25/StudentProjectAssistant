from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, List


def _format_list(items: List[str]) -> List[str]:
    return [item.strip() for item in items if item and item.strip()]


def _derive_topic_focus(title: str, domain: str, description: str) -> str:
    title_parts = [word for word in re.split(r"\W+", title) if word]
    if title_parts:
        return " ".join(title_parts[:6])

    description_parts = [word for word in re.split(r"\W+", description) if word]
    if description_parts:
        return " ".join(description_parts[:4])

    return domain.strip() or "project"


def _recommend_technology(title: str, domain: str, description: str) -> Dict[str, List[str]]:
    text = f"{title} {domain} {description}".lower()

    frontend = ["HTML5", "CSS3", "Bootstrap 5", "JavaScript"]
    backend = ["Python", "Flask"]
    database = ["SQLite"]
    ai_ml = ["Google Gemini API", "google-generativeai"]
    deployment = ["Render", "Railway", "PythonAnywhere"]

    if any(keyword in text for keyword in ["android", "ios", "mobile", "flutter", "react native"]):
        frontend = ["Flutter", "Dart"] if "flutter" in text else ["React Native", "TypeScript"]
        backend = ["Node.js", "Express.js", "Python FastAPI"]
        database = ["Firebase Firestore", "PostgreSQL"]
        ai_ml = ["TensorFlow Lite", "OpenCV", "Google Gemini API"]
        deployment = ["Firebase", "Google Play Console / App Store Connect"]

    elif any(keyword in text for keyword in ["iot", "sensor", "embedded", "arduino", "raspberry pi"]):
        frontend = ["React", "Tailwind CSS"]
        backend = ["Python FastAPI", "MQTT (Eclipse Mosquitto)"]
        database = ["InfluxDB", "PostgreSQL"]
        ai_ml = ["scikit-learn", "Pandas", "NumPy"]
        deployment = ["Docker", "Azure IoT Hub", "AWS IoT Core"]

    elif any(keyword in text for keyword in ["blockchain", "web3", "smart contract", "ethereum"]):
        frontend = ["React", "Web3.js / Ethers.js"]
        backend = ["Node.js", "Express.js"]
        database = ["PostgreSQL", "IPFS"]
        ai_ml = ["Not mandatory", "Optional: Fraud detection with scikit-learn"]
        deployment = ["Vercel", "Hardhat", "Infura / Alchemy"]

    elif any(keyword in text for keyword in ["ai", "ml", "machine learning", "deep learning", "nlp", "computer vision"]):
        frontend = ["React", "Bootstrap 5"]
        backend = ["Python", "FastAPI"]
        database = ["PostgreSQL", "MongoDB"]
        ai_ml = ["PyTorch", "TensorFlow", "scikit-learn", "Hugging Face Transformers"]
        deployment = ["Docker", "Render", "Hugging Face Spaces"]

    elif any(keyword in text for keyword in ["ecommerce", "shopping", "portal", "management system", "website"]):
        frontend = ["React", "Tailwind CSS"]
        backend = ["Node.js", "Express.js"]
        database = ["MySQL", "PostgreSQL"]
        ai_ml = ["Optional: Recommendation models with Python"]
        deployment = ["Vercel", "Railway", "Render"]

    return {
        "Frontend Technologies": frontend,
        "Backend Technologies": backend,
        "Database": database,
        "AI/ML Libraries": ai_ml,
        "Deployment Platform": deployment,
    }


def _fallback_content(title: str, domain: str, description: str) -> Dict[str, Any]:
    keywords = [word for word in re.split(r"\W+", f"{title} {domain} {description}") if word]
    keyword_hint = ", ".join(dict.fromkeys(word.lower() for word in keywords[:8])) or domain.lower()
    topic_focus = _derive_topic_focus(title, domain, description)

    project_objectives = _format_list(
        [
            f"Develop a focused {topic_focus} solution for the {domain.lower()} domain.",
            f"Automate documentation and planning tasks for the {topic_focus} project idea.",
            f"Provide actionable analysis, timelines, UML, and SRS content based on the project description: {description[:180]}.",
        ]
    )

    project_scope = _format_list(
        [
            f"Covers requirement analysis for {topic_focus}.",
            f"Generates documentation, UML outlines, and viva preparation content for {title}.",
            "Does not implement production deployment or collect live external data.",
        ]
    )

    project_modules = _format_list(
        [
            f"{topic_focus} Input and Validation Module",
            f"{topic_focus} Analysis Module",
            f"{topic_focus} IEEE SRS Generator Module",
            f"{topic_focus} UML Generator Module",
            f"{topic_focus} Technology Recommendation Module",
            f"{topic_focus} Timeline Generator Module",
            f"{topic_focus} Documentation Generator Module",
            f"{topic_focus} Viva Preparation Module",
            f"{topic_focus} PDF Export Module",
        ]
    )

    expected_outcomes = _format_list(
        [
            f"A structured project brief for {title} ready for academic review.",
            f"A complete SRS draft for {topic_focus} aligned with IEEE-style sections.",
            f"UML descriptions and PlantUML snippets tailored to {topic_focus}.",
            f"A presentation-ready project report with viva support material for {title}.",
        ]
    )

    ieee_srs = {
        "Introduction": f"{title} is a {domain.lower()}-focused academic project designed to assist final year students.",
        "Purpose": f"To transform the {topic_focus} idea into a structured set of requirements, design artifacts, and documentation.",
        "Scope": f"The system helps students generate documentation and planning output specifically for {title}.",
        "Overall Description": f"The application accepts title, domain, and description inputs, then produces organized academic project artifacts for {topic_focus}.",
        "Functional Requirements": [
            f"The system shall accept project title, domain, and description for {title}.",
            f"The system shall generate documentation and design outputs tailored to {topic_focus}.",
            f"The system shall allow the user to download a PDF report for {title}.",
        ],
        "Non-Functional Requirements": [
            "The system shall be easy to use and responsive.",
            "The system shall return results in a readable and structured format.",
            "The system shall store generated reports in SQLite.",
        ],
        "System Features": [
            f"AI-assisted analysis for {topic_focus}",
            f"IEEE SRS generation for {title}",
            f"UML code generation based on {topic_focus}",
            f"Timeline and report outline generation for {title}",
        ],
        "Assumptions and Constraints": [
            "Gemini API access may require a valid API key.",
            "Generated artifacts are meant for academic guidance and should be reviewed by the student.",
        ],
    }

    uml = {
        "Use Case Diagram": {
            "description": "Shows how a student interacts with the mentor platform to generate analysis, documentation, UML, and PDF exports.",
            "plantuml": """@startuml
left to right direction
actor Student
rectangle \"AI Final Year Project Mentor\" {
  usecase \"Enter Project Details\" as UC1
  usecase \"Generate Project Analysis\" as UC2
  usecase \"Generate SRS\" as UC3
  usecase \"Generate UML\" as UC4
  usecase \"Download PDF\" as UC5
}
Student --> UC1
Student --> UC2
Student --> UC3
Student --> UC4
Student --> UC5
@enduml""",
        },
        "Class Diagram": {
            "description": "Represents the Flask app, AI generator, PDF generator, and database-backed submission storage.",
            "plantuml": """@startuml
class Submission {
  +id: int
  +project_title: str
  +project_domain: str
  +project_description: str
  +generated_json: str
}
class AIGenerator {
  +generate_full_project_mentor_content()
}
class PDFGenerator {
  +build_pdf_report()
}
class FlaskApp {
  +index()
  +generate()
  +result()
  +download_pdf()
}
FlaskApp --> AIGenerator
FlaskApp --> PDFGenerator
FlaskApp --> Submission
@enduml""",
        },
        "Sequence Diagram": {
            "description": "Illustrates the request flow from input submission to AI generation, database storage, result rendering, and PDF download.",
            "plantuml": """@startuml
actor Student
participant FlaskApp
participant AIGenerator
database SQLite
participant PDFGenerator
Student -> FlaskApp: Submit project form
FlaskApp -> AIGenerator: Generate structured content
AIGenerator --> FlaskApp: Return project report data
FlaskApp -> SQLite: Store submission
SQLite --> FlaskApp: Submission ID
FlaskApp --> Student: Render result page
Student -> FlaskApp: Request PDF download
FlaskApp -> PDFGenerator: Build PDF from saved content
PDFGenerator --> FlaskApp: PDF bytes
FlaskApp --> Student: Download file
@enduml""",
        },
        "Activity Diagram": {
            "description": "Shows the end-to-end activity from user entry through generation and export.",
            "plantuml": """@startuml
start
:Enter project title, domain, and description;
:Validate form inputs;
:Generate AI-driven documentation;
:Store report in SQLite;
:Render analysis and SRS output;
if (Download PDF?) then (yes)
  :Build PDF report;
  :Send file to user;
else (no)
  :Allow user to review on page;
endif
stop
@enduml""",
        },
    }

    technology_recommendation = _recommend_technology(title, domain, description)

    timeline = [
        {"Week": 1, "Phase": "Requirement Analysis", "Task": "Gather scope, inputs, and expected outputs."},
        {"Week": 2, "Phase": "Requirement Analysis", "Task": "Finalize features, constraints, and report structure."},
        {"Week": 3, "Phase": "Design", "Task": "Create architecture, database schema, and UI wireframe."},
        {"Week": 4, "Phase": "Design", "Task": "Define templates, routes, and PDF layout."},
        {"Week": 5, "Phase": "Development", "Task": "Implement form handling and SQLite persistence."},
        {"Week": 6, "Phase": "Development", "Task": "Integrate Gemini-backed generation logic."},
        {"Week": 7, "Phase": "Development", "Task": "Implement IEEE SRS and UML output generation."},
        {"Week": 8, "Phase": "Development", "Task": "Add technology recommendations and timeline generator."},
        {"Week": 9, "Phase": "Development", "Task": "Build viva preparation and documentation modules."},
        {"Week": 10, "Phase": "Testing", "Task": "Test form validation, database storage, and output rendering."},
        {"Week": 11, "Phase": "Testing", "Task": "Verify PDF generation and content completeness."},
        {"Week": 12, "Phase": "Deployment", "Task": "Prepare deployment, documentation, and final checks."},
    ]

    documentation = {
        "Abstract": f"{title} is an AI-powered assistant that converts a project idea into complete academic documentation.",
        "Synopsis": f"The system guides students from title input to structured output for SRS, UML, planning, and viva prep around {topic_focus}.",
        "Project Report Outline": [
            "Introduction",
            "Problem Statement",
            "Objectives",
            "System Design",
            "Implementation Details",
            "Testing",
            "Results",
            "Conclusion",
        ],
        "PPT Presentation Outline": [
            "Title Slide",
            "Problem Statement",
            "Objectives",
            "System Architecture",
            "Modules",
            "Demo Flow",
            "Testing",
            "Conclusion",
        ],
    }

    viva_questions = [
        {
            "question": "What problem does your project solve?",
            "answer": f"It helps students convert a project idea such as {title} into structured documentation, UML, and planning outputs.",
        },
        {
            "question": "Why did you choose this domain?",
            "answer": f"The {domain.lower()} domain is relevant because it provides a practical real-world context for the project requirements.",
        },
        {
            "question": "How does the AI part work?",
            "answer": "The backend sends a structured prompt to Gemini and converts the response into organized project sections.",
        },
        {
            "question": "What is the role of SQLite?",
            "answer": "SQLite stores each submission and its generated content so the report can be revisited and exported later.",
        },
    ]

    generic_templates = [
        (
            "Describe the main architecture of the project.",
            "Explain the system architecture, components, data flow, and key design decisions.",
        ),
        (
            "Which algorithms or models will be used in this project?",
            "Detail algorithms or AI models, data preprocessing steps, and why they suit the project's goals.",
        ),
        (
            "How will you test and validate the system?",
            "Describe unit, integration, and evaluation strategies, datasets, and success criteria.",
        ),
        (
            "What are the security and privacy considerations?",
            "Explain how sensitive data is protected, access controls, and privacy-preserving measures.",
        ),
        (
            "How will you deploy and maintain the application?",
            "Outline deployment options, CI/CD, monitoring, and maintenance plans.",
        ),
        (
            "What are the limitations and assumptions of your design?",
            "List assumptions, known limitations, and how they may affect results or scope.",
        ),
        (
            "How does your project handle scalability?",
            "Explain strategies for scaling, potential bottlenecks, and resource considerations.",
        ),
        (
            "What datasets will you use and why?",
            "Describe dataset sources, preprocessing, and suitability for the task.",
        ),
        (
            "How will you evaluate model performance?",
            "Specify metrics, validation approaches, baselines, and interpretation of results.",
        ),
        (
            "What are possible extensions for future work?",
            "Suggest enhancements, additional features, or research directions to explore later.",
        ),
    ]

    while len(viva_questions) < 20:
        index = len(viva_questions) + 1
        template = generic_templates[(index - 1) % len(generic_templates)]
        question_text = f"{template[0]} for {title} (Sample question {index})"
        answer_text = f"{template[1]} Relate this to '{keyword_hint}', the title '{title}', and the focus area '{topic_focus}'."
        viva_questions.append({"question": question_text, "answer": answer_text})

    return {
        "project_analysis": {
            "project_title": title,
            "project_domain": domain,
            "project_description": description,
            "project_objectives": project_objectives,
            "project_scope": project_scope,
            "project_modules": project_modules,
            "expected_outcomes": expected_outcomes,
        },
        "ieee_srs": ieee_srs,
        "uml": uml,
        "technology_recommendation": technology_recommendation,
        "timeline": timeline,
        "documentation": documentation,
        "viva_preparation": viva_questions,
        "source": "fallback",
    }


def _build_prompt(title: str, domain: str, description: str) -> str:
    topic_focus = _derive_topic_focus(title, domain, description)
    return f"""
You are an expert academic project mentor.
Generate a JSON object with these top-level keys:
project_analysis, ieee_srs, uml, technology_recommendation, timeline, documentation, viva_preparation.

Rules:
- Return valid JSON only.
- Use simple strings and arrays.
- For UML, include descriptions and PlantUML code for use case, class, sequence, and activity diagrams.
- Generate 20 viva questions with answers.
- Keep content specific to the project details.
- The project title is the primary source of meaning. Do not reuse generic wording across different titles.
- Every section must clearly reflect this project focus: {topic_focus}
- Mention the project title naturally in objectives, scope, modules, documentation, and viva answers.

Project Title: {title}
Project Domain: {domain}
Project Description: {description}
""".strip()


def _extract_json(text: str) -> Dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[1]
        cleaned = cleaned.rsplit("```", 1)[0]
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("Gemini response did not contain JSON.")
    return json.loads(cleaned[start : end + 1])


def _generate_with_gemini(title: str, domain: str, description: str) -> Dict[str, Any] | None:
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return None

    try:
        import google.generativeai as genai
    except Exception:
        return None

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(_build_prompt(title, domain, description))
        if not response.text:
            return None
        generated = _extract_json(response.text)
        generated["source"] = "gemini"
        return generated
    except Exception:
        return None


def generate_full_project_mentor_content(title: str, domain: str, description: str) -> Dict[str, Any]:
    generated = _generate_with_gemini(title, domain, description)
    if generated is not None:
        return generated
    return _fallback_content(title, domain, description)