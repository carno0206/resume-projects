# Sai Siddhartha Reddy | Software Development Portfolio

Six learning projects covering frontend development, backend development, databases, machine learning and generative AI. Each folder contains independent source code and setup instructions.

| Project | Technologies | Features |
| --- | --- | --- |
| [Movie Review Sentiment Analyzer](movie-review-sentiment-analyzer/) | Python, scikit-learn | TF-IDF, logistic regression, optional IMDb/CSV evaluation |
| [Personal Portfolio Website](personal-portfolio-website/) | HTML, CSS, Bootstrap | Responsive pages, theme switching, project search |
| [Taskboard — To-Do List](todo-list-app/) | React, Node.js, SQLite | Login, account-based CRUD, server sync |
| [City Weather](weather-app/) | React, Open-Meteo | Current weather, 7-day forecast, offline cache |
| [AI Chatbot](ai-chatbot-web-app/) | React, Node.js, AI API | Conversation, API integration, retry and uncertainty guidance |
| [Spendwise — Expense Tracker](django-expense-tracker/) | Python, Django, MongoDB | User accounts, private CRUD, spending charts and CSV export |

## Getting started

Clone this repository:
```bash
git clone https://github.com/carno0206/resume-projects.git
cd resume-projects
```

Open the README in the project you want to run. Requirements include Python 3.10+ (3.12 recommended), Node.js 22.13+ and internet access for installing dependencies. The chatbot requires a configured AI provider or local model. No API keys or personal contact information are included.

## Version 2 improvements and limitations
These are AI-assisted learning prototypes, not production applications. Review, run and personalize the code before presenting it in an interview. The sentiment classifier supports the IMDb benchmark or a labeled CSV; its default offline demo still uses 32 illustrative examples. No benchmark accuracy has been measured for this release. The weather app caches previous results but still needs internet for new data. The chatbot adds retry and uncertainty guidance but does not independently fact-check responses. Taskboard now uses account-based server storage and Spendwise uses MongoDB for its accounts, sessions and private expense records; both require proper hosting and security review before public use. Source code is published, not deployed as live apps.

Each project README documents installation, new features and remaining limitations.
