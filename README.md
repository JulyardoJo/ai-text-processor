# AI Text Processor

A simple Python application that uses the Google Gemini API to summarize user-provided text into 2–3 sentences.

## Project Overview

This project was built as a learning project to understand how an AI application can be structured using modular architecture.

The main focus is not only calling an AI API, but also understanding how different components should have clear responsibilities.

## Architecture

```text
User
  ↓
main.py
  ↓
services/text_service.py
  ↓
client.py
  ↓
Gemini API
  ↓
client.py
  ↓
services/text_service.py
  ↓
main.py
  ↓
Output
```

### Responsibilities

| File                       | Responsibility                                            |
| -------------------------- | --------------------------------------------------------- |
| `main.py`                  | Handles user interaction and application flow             |
| `config.py`                | Loads configuration and environment variables             |
| `client.py`                | Handles communication with the Gemini API                 |
| `services/text_service.py` | Contains text-processing business logic                   |
| `.env`                     | Stores local secrets and configuration                    |
| `.gitignore`               | Prevents sensitive/unnecessary files from being committed |

## Key Design Principle

`main.py` does not communicate directly with the Gemini API.

Instead:

```text
main.py
   ↓
text_service.py
   ↓
client.py
   ↓
Gemini API
```

This separation keeps the application modular and makes individual components easier to maintain, test, and replace.

## Features

* User text input
* AI-powered text summarization
* Gemini API integration
* Environment-based configuration
* API authentication
* JSON API requests
* Error handling
* Retry mechanism for temporary API failures
* Modular project architecture

## Technologies

* Python
* Requests
* python-dotenv
* Google Gemini API

## Project Structure

```text
ai_text_processor/
│
├── main.py
├── config.py
├── client.py
│
├── services/
│   ├── __init__.py
│   └── text_service.py
│
├── README.md
├── .gitignore
└── .env
```

> `.env`, `.venv`, `__pycache__`, and Python bytecode files are intentionally excluded from Git.

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai_text_processor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install requests python-dotenv
```

### 5. Create `.env`

Create a `.env` file in the project root:

```env
AI_API_KEY=your_gemini_api_key
AI_API_URL=your_gemini_api_url
AI_MODEL=your_gemini_model
```

Never commit the `.env` file to GitHub.

### 6. Run the application

```bash
python main.py
```

## Example

```text
=== AI Text Processor ===

Masukkan teks yang ingin diringkas:
Python adalah bahasa pemrograman yang populer...

Summary:
Python adalah bahasa pemrograman populer yang dikenal dengan sintaks
sederhana dan digunakan dalam berbagai bidang seperti web development,
data science, automation, dan artificial intelligence.
```

## Learning Objectives

This project was created to practice:

1. Python modular architecture
2. Environment variables
3. API authentication
4. HTTP requests
5. JSON request/response handling
6. Error handling
7. Retry strategies
8. Separation of responsibilities
9. Basic AI application architecture

## Future Improvements

Possible future improvements include:

* More text-processing operations
* Better structured exception handling
* Unit tests
* Logging
* Configuration validation
* Improved retry/backoff strategy
* Support for multiple AI providers
* Command-line arguments
* Web interface
