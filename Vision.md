ZENTARA AI - COMPLETE PROJECT CONTEXT
1. PROJECT OVERVIEW
Project Name: Zentara AI
Tagline: One Platform, Infinite Intelligence
Type: Full-Stack Web Application (Monorepo)
License: MIT (Open Source)
Start Date: May 2026
Status: Phase 0 - Foundation Setup

2. THE BIG PICTURE
2.1 Problem Statement
Users need multiple AI subscriptions to access different AI models (ChatGPT, Claude, Gemini). Each has strengths — some better at coding, others at creative writing, others multilingual. Using all means paying for all. Zentara AI solves this by aggregating free AI APIs into one unified platform.

2.2 Vision
Create a ChatGPT-like platform that:

Uses ONLY free AI APIs

Automatically routes queries to the best model

Provides specialized modes for different users

Works as good as paid alternatives

Is completely open-source

2.2.1 Extended Mission Statement
"Democratizing AI by intelligently uniting the world's best free AI models into a single, transparent platform — empowering students to learn fearlessly, teachers to inspire effortlessly, and developers to innovate rapidly, without cost barriers or language limits."

Hindi Version:
"दुनिया के सर्वश्रेष्ठ मुफ्त AI मॉडल्स को एक बुद्धिमान प्लेटफॉर्म में जोड़कर AI को सबके लिए सुलभ बनाना — छात्रों को सीखने, शिक्षकों को प्रेरित करने, और डेवलपर्स को नवाचार करने की शक्ति, बिना किसी बाधा के।"

2.3 Target Audience
User	Problem	Zentara Solution
Student	Can't afford ChatGPT Plus	Free access to multiple AI models
Teacher	Needs different tools for content	Learning mode, structured explanations
Developer	Wants code-specific help	Auto-routes to best coding AI
Indian User	Needs Hindi/English mixed responses	Gemini-based multilingual support
3. CORE MOTO & VALUES
Primary Moto
"One Platform, Infinite Intelligence."

Hindi Moto
"एक मंच। अनंत बुद्धिमत्ता।"

Alternative Taglines
For Developers: "Code smarter. Ship faster. All AI. One platform."
For Students: "Learn anything. Free AI tutor. Always ready."
For Teachers: "Teach better. AI-powered. Effortlessly."
Generic: "Many AIs. One Zentara."

ZENTARA Values
Letter	Value	Meaning
Z	Zero Cost	Free forever, powered by free AI APIs
E	Empowerment	AI power for everyone
N	No Limits	Multiple models, one platform
T	Transparency	Open-source, know which model is responding
A	Accessibility	Simple interface for all
R	Reliability	Automatic failover between providers
A	AI for All	Language barriers removed
4. TECHNICAL ARCHITECTURE
4.1 Tech Stack (Final)
Layer	Technology	Version	Purpose
Frontend	Next.js	14.x	React framework with SSR
Build Tool	Built-in	-	Next.js built-in bundler
Styling	Plain CSS	-	No Tailwind, manual CSS architecture
State Management	Zustand	4.x	Lightweight global state
Backend	FastAPI	0.115.x	Python async web framework
Server	Uvicorn	0.30.x	ASGI server
Database	PostgreSQL	16	Primary database
ORM	SQLAlchemy	2.0.x	Async ORM
Migrations	Alembic	1.13.x	Database version control
DB Driver	AsyncPG	0.29.x	Async PostgreSQL driver
Package Manager	pnpm	Latest	JavaScript monorepo
Python Env	venv	Built-in	Virtual environment
Containerization	Docker	Latest	Consistent environments
CI/CD	GitHub Actions	-	Automated workflows
4.2 Database Details
Property	Value
Database Name	zentara_ai_db
Schema Name	zentara
Admin User	zentara_admin
App User	zentara_app
Readonly User	zentara_readonly
Tables	users, conversations, messages, api_usage_logs, model_configs, rate_limits, message_feedback


5. AI PROVIDERS & INTEGRATION
5.1 Free APIs Being Used
Provider	Models	Best For	Daily Limit	Priority
Groq	Llama 3.3 70B, Mixtral 8x7B	General, Fast responses	Unlimited free tier	Primary
Google Gemini	1.5 Flash, 1.5 Pro	Multilingual, Hindi support	1500 req/day	Secondary
DeepSeek	Chat, Coder	Programming, Debugging	Free tier	Code Specialist
HuggingFace	Mistral, various	Fallback, experiments	30K chars/day	Fallback
5.2 Provider Failover Order
text
User Query
    ↓
1. Groq (Primary - Fast & Reliable)
    ↓ (if fails)
2. Gemini (Secondary - Best Multilingual)
    ↓ (if fails)
3. DeepSeek (Tertiary - Best for Code)
    ↓ (if fails)
4. HuggingFace (Last Resort)
    ↓ (if all fail)
5. Error: "All providers unavailable"
6. SMART ROUTING LOGIC
6.1 Query Intent Detection
User query ka analysis based on keywords:

Intent	Keywords	Route To
Code	code, function, bug, error, python, javascript, api, program, algorithm	DeepSeek
Math	calculate, solve, equation, formula, convert	Groq
Creative	story, poem, write, imagine, design, script	Gemini
Research	research, find, search, latest, explain, what is	Groq
Learning	how to, explain, teach, learn, tutorial	Gemini
General	Everything else	Groq (fastest)
6.2 Modes Available
Mode	Response Style	Target User
Auto	Default, system decides	Everyone
Code	Code with syntax, review format	Developers
Learning	Step-by-step, examples, key takeaways	Students
Creative	Creative, expressive, longer form	Writers, Teachers
Research	Detailed, analytical, cited	Researchers, Teachers
7. KEY FEATURES
Phase 1 (MVP) - Current Focus
Feature	Status	Priority
Basic Chat Interface	Planned	P0
Single AI Provider (Groq)	Planned	P0
Streaming Responses	Planned	P0
Conversation History (localStorage)	Planned	P0
Auto Mode Detection	Planned	P1
Manual Mode Selection	Planned	P1
Error Handling	Planned	P1
Dark Theme	Planned	P1
Responsive Design	Planned	P1
Phase 2 (Future)
Feature	Status
Multi-Provider Integration	Planned
Database Persistence	Planned
Code Review Mode	Planned
Learning Mode	Planned
Model Comparison View	Planned
User Authentication	Planned
API Keys for External Access	Planned
Usage Analytics Dashboard	Planned
PWA Support	Planned
8. USER INTERFACE SPECIFICATIONS
8.1 Design Philosophy
Dark-first design (Professional, AI feel)

Minimalist (Clutter-free, focus on conversations)

Accessible (WCAG 2.1 AA compliance targeted)

Responsive (Mobile, Tablet, Desktop)

No CSS framework (Manual CSS for full control)

8.2 Brand Colors
text
Primary:    #6C63FF (Purple-blue)
Secondary:  #00D9A6 (Teal)
Background: #0F0F1A (Deep dark)
Surface:    #1A1A2E (Card dark)
Text:       #FFFFFF (White primary)
Text Dim:   #B0B0C0 (Gray secondary)
Error:      #FF4757 (Red)
Warning:    #FFA502 (Orange)
Success:    #2ED573 (Green)
8.3 Key Screens
Welcome Screen - Empty state with mode suggestions

Chat Interface - Messages, streaming, input

Code Mode - Dark theme, syntax highlighting

Learning Mode - Structured explanations

Settings - Theme, preferences, usage

9. DEVELOPMENT METHODOLOGY
9.1 Approach
Agile/Scrum methodology

Solo developer with AI assistance

Build in Public philosophy

Documentation-first (SRS → Architecture → Code)

9.2 Development Flow
text
1. SRS Document (Completed ✅)
2. Folder Structure Setup (In Progress)
3. Environment Configuration
4. Backend Core (FastAPI + Database)
5. Frontend Core (Next.js + CSS)
6. Integration (Connect FE ↔ BE)
7. Smart Features (Multi-Provider, Router)
8. Testing & Polish
9. Deployment
10. Public Launch
10. CURRENT STATUS
What's Done
Complete SRS Document

Core moto and values defined

Tech stack finalized

Architecture designed

Database schema planned

Folder structure defined

What's Next (Immediate)
Root monorepo initialization

Git setup with .gitignore

Backend virtual environment

Next.js project creation

VS Code workspace configuration

PostgreSQL installation & setup

First API endpoint (health check)

11. CONSTRAINTS & GUIDELINES
Hard Constraints
Free APIs only - No paid AI services

Open source - MIT License

Self-contained - Minimal external dependencies

No Tailwind - Manual CSS architecture

pnpm workspaces - Monorepo management

Streaming required - SSE, not polling

Best Practices Being Followed
Type hints everywhere (Python)

Async/await for all I/O operations

Factory pattern for providers

Repository pattern for database

Error boundaries in React

Semantic HTML5

CSS custom properties for theming

Conventional commits

12. GLOSSARY
Term	Definition
Zentara	Brand name - derived from "Zen" (peace) + "Tara" (star)
Smart Router	Algorithm that selects best AI model per query
SSE	Server-Sent Events - streaming protocol
Provider	External AI API service (Groq, Gemini, etc.)
Mode	Pre-defined response style (Auto, Code, Learning)
Failover	Automatic switching to backup provider
RAG	Retrieval Augmented Generation (future)
MVP	Minimum Viable Product
13. CONTACT & RESOURCES
Repository: github.com/[username]/unified-ai-platform

Documentation: /docs folder in repo

License: MIT

Contributing: Open to contributors after MVP

