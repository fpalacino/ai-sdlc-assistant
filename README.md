# 🤖 AI SDLC Assistant

AI SDLC Assistant is a prototype that explores how Large Language Models (LLMs) can support the early stages of the Software Development Life Cycle (SDLC). The application generates software engineering artifacts from a simple product idea, helping developers and product teams quickly create an initial project specification.

## Features

* Generate functional requirements
* Generate user stories
* Generate acceptance criteria using the Given/When/Then format
* Generate initial test cases
* Download the generated artifacts as a Markdown file
* Simple and interactive web interface built with Streamlit

## How It Works

1. The user enters a product idea (e.g., "Build an online food ordering system").
2. The application creates a structured prompt describing the desired SDLC artifacts.
3. A local Large Language Model (Mistral running through Ollama) processes the prompt.
4. The generated requirements, user stories, acceptance criteria, and test cases are displayed in the application and can be downloaded as a Markdown document.

## Tech Stack

* Python
* Streamlit
* Ollama
* Mistral (Local LLM)

## Project Structure

```text
ai-sdlc-assistant/
│
├── app.py
├── ai_client.py
├── prompts.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-sdlc-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

### 5. Download the Mistral model

```bash
ollama run mistral
```

The first execution downloads the model locally. Subsequent executions are significantly faster.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

## Example

**Input**

> Build an online food ordering system for restaurants.

**Output**

* Functional Requirements
* User Stories
* Acceptance Criteria
* Test Cases

## Motivation

This project was created to explore how generative AI can accelerate software engineering workflows. Instead of manually drafting early project documentation, developers and product teams can quickly generate a structured starting point and refine it as the project evolves.

## Future Improvements

* Export to PDF and Word formats
* Support multiple LLMs
* Integration with Jira and GitHub Issues
* Editable generated artifacts
* Multiple prompt templates for different project types
* Persistent history of generated specifications

## Disclaimer

The generated artifacts are intended as a starting point for software projects and should be reviewed and refined by developers and product stakeholders before implementation.
