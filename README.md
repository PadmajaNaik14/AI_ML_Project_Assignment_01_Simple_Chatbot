# Simple Python Chatbot

A beginner-friendly, text-based Python chatbot built in Visual Studio Code. It combines rule-based conditional logic for common commands and greetings with the Gemini API free tier (loaded from a `.env` file) for open-ended questions.

## Project Objectives & Key Features

- **Conversational Initialization:** Welcomes the user, asks for their name, and personalizes greetings.
- **Hybrid Response Flow:** Uses `if-elif-else` logic for greetings, identity questions, thanks, help, blank inputs, and exit commands, and falls back to Gemini for unsupported/general questions.
- **Continuous Loop:** Supports multi-turn conversations in a `while` loop until the user types `exit` or `quit`.
- **Input & Edge-Case Handling:** Normalizes casing and whitespace, handles empty inputs gracefully, and catches API/rate-limit errors.
- **Secret Management:** Reads `GEMINI_API_KEY` from a local `.env` file via `python-dotenv` while keeping `.env` excluded from Git.

## Technologies & Python Concepts Used

- **Language:** Python 3
- **IDE:** Visual Studio Code
- **Version Control:** Git & GitHub
- **Libraries:** `google-genai`, `python-dotenv`
- **Core Concepts:** Variables, functions, `input()`/`print()`, string normalization, `if-elif-else`, `while` loops, exception handling, virtual environments, environment variables

## Project Structure

Simple-Python-Chatbot/
├── chatbot.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshot

## Setup & Virtual Environment

Run the following commands in the VS Code terminal:

1. **Clone the repository:**
   git clone [https://github.com/YOUR_USERNAME/Simple-Python-Chatbot.git](https://github.com/PadmajaNaik14/AI_ML_Project_Assignment_01_Simple_Chatbot)
   cd Simple-Python-Chatbot

2. **Create a virtual environment:**
   python -m venv venv

3. **Activate the virtual environment:**
   - **Windows (CMD):** `venv\Scripts\activate.bat`
   - **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
   - **macOS / Linux:** `source venv/bin/activate`

4. **Install dependencies:**
   pip install --upgrade pip
   pip install -r requirements.txt

5. **Configure the `.env` file:**
   Create a `.env` file in the project root (do **not** commit it to GitHub):
   GEMINI_API_KEY=your_api_key_here

## Running the Chatbot

python chatbot.py

## Sample Execution Output
<img width="983" height="291" alt="Screenshot AI 1" src="https://github.com/user-attachments/assets/0e82b8f0-86bf-4690-8082-c83f2174339a" />


