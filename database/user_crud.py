from database.db import get_db

def create_user(user_data):
    db = get_db()
    return db.users.insert_one(user_data)

def get_user_by_email(email):
    db = get_db()
    return db.users.find_one({"email": email})

def update_user(email, update_data):
    db = get_db()
    db.users.update_one({"email": email}, {"$set": update_data})
    return db.users.find_one({"email": email})
