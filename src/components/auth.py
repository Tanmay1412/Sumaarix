import json
import os
import hashlib
from datetime import datetime

USERS_FILE = "users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def user_exists(username):
    users = load_users()
    return username in users

def register_user(username, email, password):
    if user_exists(username):
        return False, "Username already exists"
    
    users = load_users()
    users[username] = {
        "email": email,
        "password": hash_password(password),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    save_users(users)
    return True, "Account created successfully!"

def verify_user(username, password):
    users = load_users()
    if username not in users:
        return False, "Username not found"
    
    if users[username]["password"] == hash_password(password):
        return True, "Login successful!"
    return False, "Incorrect password"
