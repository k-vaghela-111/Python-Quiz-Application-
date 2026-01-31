import requests

# API parameters
parameters = {
    "amount": 10,      # Number of questions
    "type": "boolean"  # True/False type questions
}

# Fetch data from Open Trivia DB
response = requests.get(
    url="https://opentdb.com/api.php",
    params=parameters
)
response.raise_for_status()  # Raise error if request fails

# Extract questions
data = response.json()
question_data = data["results"]