# Logbook Filling API

## Description
This project is a python code that fills a daily logbook using AI summaries of tasks, accomplishments, learnings, challenges, and strategies. The codes takes inputes hints then genarates and uploads to yours docs folder in your drive

## Features
- Connects to Google Docs using a service account.
- Generates AI summaries for logbook entries.
- Returns the completed logbook text ready to save to the Google Doc.

## Setup / Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Randy-TAR/Agent-aided-logbook-filler.git

2. Create a virtual environment:
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3. Install dependencies:
pip install -r requirements.txt

4. Set environment variables in a .env file:
GEMINI_API_KEY=your_google_api_key
SERVICE_ACCOUNT_FILE=path_to_your_service_account.json
DOCUMENT_ID=your_google_doc_id

5. Run the main script:
python logbook_filler.py

<!-- Steps to get your Service Account JSON file -->

1. Go to Google Cloud Console

URL: https://console.cloud.google.com/

Sign in with your Google account.

2. Create a new project (if you don’t have one)

Click the project dropdown → “New Project”

Give it a name, e.g., logbook-project

Click Create

3. Enable Google Docs API

Go to APIs & Services → Library

Search for Google Docs API

Click Enable

4. Create a Service Account

Go to APIs & Services → Credentials → Create Credentials → Service Account

Give it a name, e.g., logbook-service-account

Click Create and Continue → you can skip roles for now → Done

5. Create a JSON Key

Click on your service account

Go to Keys → Add Key → Create new key

Select JSON and click Create

The JSON file will download automatically (this is your my-logbook-filling-project-e6d860377914.json file)

Keep it safe! Do not push it publicly.

6. Share your Google Doc with the Service Account

Open your Google Doc

Click Share

Add the service account email (looks like logbook-service-account@project-id.iam.gserviceaccount.com) with Editor access

7. Use it in your project

Place the JSON file in your project folder

In .env:

SERVICE_ACCOUNT_FILE=my-logbook-filling-project-e6d860377914.json
DOCUMENT_ID=your_google_doc_id
