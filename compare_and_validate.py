# import json

# # Step 1: Load questions from JSON file
# with open("questions.json", "r", encoding="utf-8") as f:
#     questions_list = json.load(f)

# # Step 2: Put questions in object1 (id as key)
# questions_object = {q["id"]: q["question"] for q in questions_list}
# print("Questions Object:")
# print(questions_object)

# # # Step 3: Dummy API config (now local file)
# DATA_FILE = "user_data.json"

# # Step 5: Store API responses in object2
# with open(DATA_FILE, "r", encoding="utf-8") as f:
#     api_data = json.load(f)
# # print(api_data)

# users = api_data["data"]
# per_page = api_data["per_page"]
# total = api_data["total"]
# total_pages = api_data["total_pages"]

# answers_object = {}
# answers_object[1] = per_page
# answers_object[2] = total
# answers_object[3] = next((u["email"] for u in users if u["id"] == 3), "Not found")
# answers_object[4] = users[0]["first_name"] + " " + users[0]["last_name"]
# answers_object[5] = total_pages
# answers_object[6] = [u["first_name"] for u in users]
# answers_object[7] = f"{round((per_page / total) * 100, 2)}%"

# # Step 6: Print questions and answers
# import time

# for qid, question in questions_object.items():
#     print(f"Q{qid}: {question}")
#     print(f"A: {answers_object[qid]}\n")
#     time.sleep(1)


import json
import requests
import time
from db import connect_to_mysql
# -------------------------------
# Step 2: Read all questions from JSON file
# -------------------------------
with open("questions.json", "r", encoding="utf-8") as f:
    questions_list = json.load(f)

# -------------------------------
# Step 3: Put all questions in an object
# -------------------------------
questions_object = {q["id"]: q["question"] for q in questions_list}

# -------------------------------
# Step 4: API key hit with questions saved in object
# -------------------------------
# Base URL of JSON server
BASE_URL = "http://localhost:3000/answers"

# Object to store API responses
api_responses = {}

for qid, question_text in questions_object.items():
    try:
        # GET request using query param ?id=
        response = requests.get(f"{BASE_URL}?id={qid}")
        
        if response.status_code == 200:
            data = response.json()
            if data:  # array has at least one object
                answer_text = data[0].get("answer", "No answer")
            else:
                answer_text = "No answer found"
        else:
            answer_text = f"Error: {response.status_code}"

        # -------------------------------
        # Step 5: Store API response in object 2
        # -------------------------------
        api_responses[qid] = {
            "question": question_text,
            "answer": answer_text
        }

    except requests.exceptions.RequestException as e:
        api_responses[qid] = {
            "question": question_text,
            "answer": f"Request failed: {e}"
        }

# -------------------------------
# Print output
# -------------------------------
for qid, qa in api_responses.items():
    print(f"Q{qid}: {qa['question']}")
    print(f"A: {qa['answer']}")
    print("-"*50)
    time.sleep(1)

answers_object = {}

for qid in questions_object:
    # call your DB function
    db_result = connect_to_mysql(query_id=qid)
    
    # store the result in dictionary
    answers_object[qid] = {
        "question": questions_object[qid],
        "answer": db_result  # DB results as list of dicts
    }

