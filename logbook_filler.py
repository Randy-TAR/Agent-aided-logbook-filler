
from phi.agent import Agent 
from phi.model.google import Gemini 
from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime
import os

from dotenv import load_dotenv
load_dotenv( )

google_api_key= os.getenv("GEMINI_API_KEY")

google_ai_model = Gemini(id="gemini-1.5-flash", api_key=google_api_key)

SCOPES = ['https://www.googleapis.com/auth/documents'] # permission level to have access to read/write in the doc

# loads and authenticates using your Service Account JSON file
creds = service_account.Credentials.from_service_account_file(
    os.getenv("SERVICE_ACCOUNT_FILE"), scopes=SCOPES
)
# connect to the Google Docs API
service = build('docs', 'v1', credentials=creds)
document_id = os.getenv("DOCUMENT_ID")


logbook_agent = Agent(
    name="LogBook Filling Agent",
    model=google_ai_model
)
# Function to get a short AI-generated summary
def get_ai_summary(prompt):
    response = logbook_agent.run(prompt)
    return response.content if hasattr(response, "content") else str(response)


# Date
today_str = datetime.now().strftime("%m/%d/%y")

# Raw Inputs
task_assigned = input("Enter the task assigned: ")
accomplishment= input("Enter your accomplishment or progress: ")
learning= input("Enter what you learned in the accomplishment: ")
challenges= input("Enter the challenges and difficulties faced in the task: ")
strategies= input("Enter the strategies used to faced this challanges: ")

# AI summaries
task = get_ai_summary(f"Rewrite in less than 10 words, my task assigned based on the hint/keywords: {task_assigned}")
accomplishments = get_ai_summary(f"Rewrite in less than 50 words, my task accomplishments based on the hint/keywords: {accomplishment}")
learnings = get_ai_summary(f"Rewrite in less than 50 words my learning expirience based on the hint/keywords: {learning}")
challenges = get_ai_summary(f"Rewrite in less than 50 words the challenges i faced based on the hint/keywords: {challenges}")
strategies = get_ai_summary(f"Rewrite in less than 50 words the strategies i used to accomplish this challenges based on the hint/keywords: {strategies}")

# Final report text
report = (f"""Subject: Report for {today_str}
Intern Daily Report
Date: {today_str}
Task Assigned: {task}
Accomplishments: {accomplishments}
Learnings: {learnings}
Challenges Faced: {challenges}
Strategies to overcome Challenges: {strategies}
""")

# # Get the document to find its current length
# doc = service.documents().get(documentId=document_id).execute()
# end_index = doc['body']['content'][-1]['endIndex'] - 1  # position before last newline

# Insert into Google Doc
# requests = [
#     {'insertText': {'location': {'index': end_index}, 'text': report}}
# ]
requests = [
    {'insertText': {'location': {'index': 1}, 'text': report}}
]

service.documents().batchUpdate(
    documentId=document_id,
    body={'requests': requests}
).execute()

print("Daily report added to Google Doc!")