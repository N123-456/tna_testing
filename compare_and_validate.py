import json
import requests
import time
import pandas as pd
from db import connect_to_mysql

# -------------------------------
# Step 1: Load questions from JSON file
# -------------------------------
with open("questions.json", "r", encoding="utf-8") as f:
    questions_list = json.load(f)

# Convert questions list to a dictionary: {id: question_text}
questions_object = {q["id"]: q["question"] for q in questions_list}

# -------------------------------
# Step 2: Define API base URL
# -------------------------------
BASE_URL = "http://localhost:3000/answers"

# Object to store API responses
api_responses = []

# -------------------------------
# Step 3: Fetch answers from API for each question
# -------------------------------
for qid, question_text in questions_object.items():
    try:
        response = requests.get(f"{BASE_URL}?id={qid}")
        if response.status_code == 200:
            data = response.json()
            answer_text = data[0].get("answer", "No answer") if data else "No answer found"
        else:
            answer_text = f"Error: {response.status_code}"
    except requests.exceptions.RequestException as e:
        answer_text = f"Request failed: {e}"

    # Store response in a list of dictionaries for Excel
    api_responses.append({
        "id": qid,
        "question": question_text,
        "answer": answer_text
    })

    # Optional delay to avoid overloading API
    time.sleep(1)

# -------------------------------
# Step 4: Save API responses to Excel
# -------------------------------
# df = pd.DataFrame(api_responses)
# df.to_excel("api_responses.xlsx", index=False)
# print("API responses saved to 'api_responses.xlsx'")

# -------------------------------
# Step 5: Fetch and print DB results (optional)
# -------------------------------
query_id = 1
db_results = connect_to_mysql(query_id=10)
print("Database Results:")
for record in db_results:
    print(record)
