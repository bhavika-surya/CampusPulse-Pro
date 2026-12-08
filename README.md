# CampusPulse Pro

A campus issue management platform. Students report problems such as Wi-Fi outages, broken projectors or cleanliness issues. The system classifies each issue, detects duplicates, tracks its status, shows analytics charts, and answers common questions through a knowledge assistant.

**Live demo:** [https://campuspulse-pro.onrender.com](https://campuspulse-pro.onrender.com)

*Hosted on a free plan, so the first load after a quiet period can take 30-50 seconds to wake up.*

## Features

- **Issue reporting** form for students
- **Rule-based classification** that assigns a category and a priority (High / Medium / Low) from keywords in the issue
- **Duplicate detection** that combines keyword matching, location matching and text similarity to flag repeat reports
- **Student dashboard** to track issues and update their status (Pending, In Progress, Resolved)
- **Analytics charts** for category, priority and status (Chart.js)
- **Campus knowledge assistant** that answers common questions from a campus knowledge base using keyword matching

## Tech stack

- **Backend:** Python, Flask, Flask-CORS
- **Frontend:** HTML, CSS, JavaScript, Chart.js
- **Data storage:** JSON file
- **Deployment:** Render

## API endpoints

- `GET /api/health` checks that the server is running
- `GET /api/issues` returns all issues
- `POST /api/issues` submits a new issue (it is classified and checked for duplicates automatically)
- `PUT /api/issues/<id>/status` updates the status of an issue
- `POST /api/assistant` asks the knowledge assistant a question

## Run it on your own computer

1. Install the requirements: `pip install -r backend/requirements.txt`
2. Start the server: `python backend/app.py`
3. Open `http://127.0.0.1:5000` in your browser

## Future improvements

- Replace keyword matching with TF-IDF or machine-learning-based similarity
- Store data in a database such as PostgreSQL instead of a JSON file
- Add student and admin login

## Author

Built by Bhavika Surya, B.Tech Data Science and Data Analytics.