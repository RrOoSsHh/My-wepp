import requests
import json
import sys
sys.path.append("..")
from config import token

def get_user_info(user_id):
    url = f"https://api.telegram.org/bot{token}/getchat?chat_id={user_id}"
    response = requests.get(url)
    data = json.loads(response.text)
    
    usernames = "مافي يوزر"
    if "result" in data and "active_usernames" in data["result"]:
        usernames = " ".join([f"@{username}" for username in data["result"]["active_usernames"]])
    
    return usernames
