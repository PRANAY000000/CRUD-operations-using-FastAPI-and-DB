from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import mysql.connector
from typing import Optional

app = FastAPI()


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="Pranay@@2004",
        database="test"
    )


class UserRegister(BaseModel):
    username: str
    password: str
    full_name: Optional[str] = None
    email: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

class EditProfile(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    bio: Optional[str] = None

# We'll store a global "session" dictionary just for demo
logged_in_users = {}


# Register 

@app.post("/register")
def register(user: UserRegister):
    conn = get_db_connection()
    cursor = conn.cursor()

  
    cursor.execute("SELECT * FROM users WHERE username=%s", (user.username,))
    if cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=400, detail="Username already exists")

    cursor.execute(
        "INSERT INTO users (username, password, full_name, email) VALUES (%s, %s, %s, %s)",
        (user.username, user.password, user.full_name, user.email)
    )
    conn.commit()
    conn.close()

    return {"message": "User registered successfully"}


# Login user (authentication)

@app.post("/login")
def login(user: UserLogin):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (user.username, user.password))
    record = cursor.fetchone()
    conn.close()

    if not record:
        raise HTTPException(status_code=401, detail="Access denied")

    # Simulate session (simple)
    logged_in_users[user.username] = True
    return {"message": f"Welcome {user.username}!", "status": "logged_in"}


# Dashboard 

@app.get("/dashboard/{username}")
def dashboard(username: str):
    if username not in logged_in_users:
        raise HTTPException(status_code=403, detail="Access denied")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT username, full_name, email, bio FROM users WHERE username=%s", (username,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"profile": user}


# Edit profile 

@app.put("/edit_profile/{username}")
def edit_profile(username: str, update: EditProfile):
    if username not in logged_in_users:
        raise HTTPException(status_code=403, detail="Access denied")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE username=%s", (username,))
    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=404, detail="User not found")

    query = "UPDATE users SET full_name=%s, email=%s, bio=%s WHERE username=%s"
    cursor.execute(query, (update.full_name, update.email, update.bio, username))
    conn.commit()
    conn.close()

    return {"message": "Profile updated successfully"}


# Logout 

@app.post("/logout/{username}")
def logout(username: str):
    if username in logged_in_users:
        del logged_in_users[username]
        return {"message": f"{username} logged out successfully"}
    else:
        raise HTTPException(status_code=403, detail="User not logged in")
