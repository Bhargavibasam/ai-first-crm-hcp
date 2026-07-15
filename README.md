# AI-First CRM HCP Module

An AI-powered Healthcare Professional (HCP) Interaction Management module built using React, FastAPI, PostgreSQL, LangGraph, and Gemini LLM.

The system allows field representatives to log HCP interactions using either structured data entry or natural language conversation. An AI agent powered by LangGraph intelligently decides the required CRM action and executes the appropriate tool.

---

# Project Overview

Traditional CRM systems require users to manually enter structured information.

This project introduces an AI-first approach where users can communicate naturally with the CRM assistant.

Example:

"Met Dr Rao today and discussed diabetes treatment"

The AI agent extracts relevant details, validates information, and automatically stores the interaction.

The agent can also search, edit, summarize, and suggest follow-up actions for existing interactions.

---

# Features

## Interaction Management

- Log HCP interactions using natural language
- Extract interaction details using Gemini LLM
- Store records in PostgreSQL database
- Edit existing interaction information
- Search previous interactions


## AI Capabilities

- Intent detection using LangGraph agent
- Automated tool selection
- Interaction summarization
- Follow-up recommendations
- Conversational CRM assistant


---

# Tech Stack

## Frontend

- React
- JavaScript
- Axios
- CSS


## Backend

- Python
- FastAPI
- SQLAlchemy


## AI

- LangGraph
- Gemini LLM


## Database

- PostgreSQL


---

# System Architecture


```
User
 |
 |
React Frontend
 |
 |
FastAPI Backend
 |
 |
LangGraph AI Agent
 |
 |-------------------------------
 |        |        |       |      |
Log     Edit    Search  Summary Follow-up
Tool    Tool    Tool     Tool     Tool
 |
 |
Gemini LLM + PostgreSQL
```


---

# LangGraph Agent Workflow


The LangGraph agent acts as the decision-making layer of the CRM.

User requests are analyzed by the router node.

Based on the detected intent, the agent selects the required tool.


Example:

```
User Request

      |

LangGraph Router

      |

----------------------------

Log Interaction

Edit Interaction

Search Interaction

Summarize Interaction

Follow-up Suggestion

```

---

# LangGraph Tools

## 1. Log Interaction Tool

Purpose:

Captures new HCP interactions.

Workflow:

```
User Message
      |
Gemini Extraction
      |
Validation
      |
Save to PostgreSQL
```


---

## 2. Edit Interaction Tool

Purpose:

Allows modification of existing CRM records.

Example:

```
Change interaction 22 sentiment to Positive
```

Workflow:

```
User Request
      |
Intent Detection
      |
Database Update
```


---

## 3. Search Interaction Tool

Purpose:

Retrieves previous HCP interactions.

Example:

```
Show interactions with Dr Rao
```

Workflow:

```
Search Request
      |
Database Query
      |
Return Matching Records
```


---

## 4. Summarize Interaction Tool

Purpose:

Creates professional CRM summaries.

Example:

```
Summarize interaction 22
```

Workflow:

```
Fetch Interaction
      |
Gemini Processing
      |
Generated Summary
```


---

## 5. Follow-up Suggestion Tool

Purpose:

Provides recommended next actions for field representatives.

Example:

```
What should I do after interaction 22?
```

Workflow:

```
Interaction Context
      |
Gemini Analysis
      |
Follow-up Recommendations
```


---

# Project Structure

```
backend/
|
├── app/
|   |
|   ├── ai/
|   |   ├── workflow.py
|   |   ├── router.py
|   |   ├── extractor.py
|   |   └── state.py
|   |
|   ├── tools/
|   |   ├── log_interaction.py
|   |   ├── edit_interaction.py
|   |   ├── search_interaction.py
|   |   ├── summarize_interaction.py
|   |   └── followup_interaction.py
|   |
|   ├── models/
|   ├── routers/
|   └── services/
|   └── schemas/
|   └── database/
|
frontend/
|
└── src/
    |
    ├── components/
    ├── services/
    └── assets/

```

---

# Installation

## Backend Setup

Navigate to backend:

```
cd backend
```

Create virtual environment:

```
python -m venv venv
```

Activate environment:

Windows:

```
venv\Scripts\activate
```


Install dependencies:

```
pip install -r requirements.txt
```


Create `.env` file:

```
GEMINI_API_KEY=your_api_key
DATABASE_URL=your_postgres_connection
```


Run backend:

```
uvicorn main:app --reload
```


---

## Frontend Setup

Navigate to frontend:

```
cd frontend
```

Install packages:

```
npm install
```


Start React application:

```
npm run dev
```


---

# Demo Flow

The following scenarios demonstrate the AI agent:

## Log Interaction

```
Met Dr Rao today and discussed diabetes product
```


## Edit Interaction

```
Change interaction 22 sentiment to Positive
```


## Search Interaction

```
Show my interactions with Dr Rao
```


## Summarize Interaction

```
Summarize interaction 22
```


## Follow-up Suggestions

```
What should I do after interaction 22?
```


---

# Conclusion

This project demonstrates an AI-first CRM approach where LangGraph enables intelligent tool selection and Gemini provides natural language understanding and generation capabilities.

The system transforms traditional CRM workflows into conversational AI-powered experiences for healthcare field representatives.