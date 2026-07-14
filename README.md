# 🍽️ Personal Chef AI

A production-ready AI-powered Personal Chef application built using **FastAPI**, **LangChain**, and **Google Gemini**. The application acts as a virtual chef that recommends healthy recipes, provides cooking instructions, estimates calories, and can be extended with RAG, nutrition analysis, and meal planning.

---

# 📌 Features

* 🤖 AI-powered recipe recommendations
* 🥗 Healthy meal suggestions
* 🍳 Step-by-step cooking instructions
* ⏱ Preparation and cooking time
* 🔥 Estimated calorie information
* ⚡ FastAPI REST API
* 📖 Interactive Swagger UI
* 🔗 Google Gemini integration using LangChain
* 🏗 Modular project structure for future scalability

---

# 🛠 Tech Stack

### Backend

* Python 3.11+
* FastAPI
* Uvicorn

### AI

* Google Gemini 3.5 Flash
* LangChain
* langchain-google-genai

### Environment

* Python-dotenv

---

# 📂 Project Structure

```text
personal-chef-ai/
│
├── app
│   ├── agents
│   │      chef_agent.py
│   │
│   ├── prompts
│   │      prompt.py
│   │
│   ├── tools
│   │      search_tool.py
│   │
│   └── routes
│          chef_route.py
│
├── .env
├── main.py
├── requirements.txt
└── README.md
```

---

# 📁 Folder Description

## app/

Contains the complete application logic.

---

## agents/

Responsible for communicating with the Large Language Model.

Current file:

```
chef_agent.py
```

Responsibilities:

* Loads Gemini model
* Creates prompts
* Sends requests to Gemini
* Returns AI-generated responses

---

## prompts/

Contains reusable prompt templates.

Current file:

```
prompt.py
```

Example:

```python
CHEF_PROMPT = """
You are Personal Chef AI.

You help users cook healthy and delicious meals.

For every recipe include:

- Recipe Name
- Ingredients
- Cooking Steps
- Preparation Time
- Calories
"""
```

---

## routes/

Contains FastAPI endpoints.

Current file:

```
chef_route.py
```

Responsibilities:

* Receives API requests
* Validates request data
* Calls the Chef Agent
* Returns JSON responses

---

## tools/

Contains helper utilities.

Example future tools:

* Recipe Search
* Nutrition Calculator
* Grocery List Generator
* Allergy Checker

---

## .env

Stores environment variables.

Example:

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

## main.py

Entry point of the FastAPI application.

Creates the FastAPI application and registers all routes.

---

## requirements.txt

Contains all project dependencies.

Example:

```
fastapi
uvicorn
langchain
langchain-google-genai
python-dotenv
google-genai
```

---

# 🏗 Architecture

```text
                User
                  │
                  ▼
          FastAPI Route
                  │
                  ▼
            Chef Agent
                  │
                  ▼
             Prompt File
                  │
                  ▼
       Google Gemini Model
                  │
                  ▼
         AI Generated Response
                  │
                  ▼
              FastAPI API
                  │
                  ▼
                User
```

---

# ⚙ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/personal-chef-ai.git
```

```bash
cd personal-chef-ai
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create Environment File

Create a file named

```
.env
```

Add

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

# ▶ Running the Application

Start the FastAPI server.

```bash
uvicorn main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 📬 API Endpoint

## POST /chef

Request

```json
{
    "query": "Suggest a healthy Indian breakfast under 400 calories."
}
```

Example Response

```json
{
    "response": "Recipe Name: Paneer Stuffed Moong Dal Cheela...\n\nIngredients...\n\nCooking Steps...\n\nPreparation Time...\n\nCalories..."
}
```

---

# 🧠 Prompt Design

The application instructs Gemini to always include:

* Recipe Name
* Ingredients
* Cooking Steps
* Preparation Time
* Calories

This ensures every response follows a consistent format.

---

# 🚀 Future Enhancements

* Recipe dataset integration
* Retrieval-Augmented Generation (RAG)
* ChromaDB / FAISS vector database
* Nutrition calculator
* Grocery list generation
* Weekly meal planner
* User preferences and memory
* Multi-agent architecture
* Docker support
* CI/CD with GitHub Actions
* Cloud deployment

---

# 📖 Learning Outcomes

This project demonstrates practical experience with:

* FastAPI
* REST API development
* Prompt Engineering
* Google Gemini API
* LangChain
* Environment variable management
* Modular AI application architecture
* AI-powered backend development

---

# 👨‍💻 Author

**Nandhini Palanivel**

Data Scientist | Machine Learning | Generative AI | FastAPI | LangChain | Google Gemini
