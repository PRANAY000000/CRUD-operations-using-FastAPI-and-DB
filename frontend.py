import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"

#initial condition

if "username" not in st.session_state:
    st.session_state.username = None


def register_user():
    st.subheader("Register")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    full_name = st.text_input("Full Name (optional)")
    email = st.text_input("Email (optional)")

    if st.button("Register"):
        data = {
            "username": username,
            "password": password,
            "full_name": full_name,
            "email": email
        }
        try:
            res = requests.post(f"{API_URL}/register", json=data)
            if res.status_code == 200:
                st.success("User registered successfully!")
            else:
                st.error(f"{res.json()['detail']}")
        except Exception as e:
            st.error(f"Server error: {e}")

def login_user():
    st.subheader("Login")
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):
        data = {"username": username, "password": password}
        try:
            res = requests.post(f"{API_URL}/login", json=data)
            if res.status_code == 200:
                st.session_state.username = username
                st.success(f"Welcome {username}!")
            else:
                st.error(f"{res.json()['detail']}")
        except Exception as e:
            st.error(f"Server error: {e}")

def show_dashboard():
    st.subheader("Dashboard")
    username = st.session_state.username

    try:
        res = requests.get(f"{API_URL}/dashboard/{username}")
        if res.status_code == 200:
            user = res.json()["profile"]
            st.json(user)
        else:
            st.error(res.json()["detail"])
    except Exception as e:
        st.error(f"Server error: {e}")

def edit_profile():
    st.subheader("Edit Profile ")
    username = st.session_state.username

    full_name = st.text_input("New Full Name")
    email = st.text_input("New Email")
    bio = st.text_area("Bio")

    if st.button("Update Profile"):
        data = {"full_name": full_name, "email": email, "bio": bio}
        try:
            res = requests.put(f"{API_URL}/edit_profile/{username}", json=data)
            if res.status_code == 200:
                st.success("Profile updated successfully!")
            else:
                st.error(res.json()["detail"])
        except Exception as e:
            st.error(f"Server error: {e}")

def logout_user():
    st.subheader("Logout")
    username = st.session_state.username
    if st.button("Logout"):
        try:
            res = requests.post(f"{API_URL}/logout/{username}")
            if res.status_code == 200:
                st.success("Logged out successfully!")
                st.session_state.username = None
            else:
                st.error(res.json()["detail"])
        except Exception as e:
            st.error(f"Server error: {e}")


# Streamlit

st.title("User Management")

if st.session_state.username:
    st.sidebar.success(f"Logged in as {st.session_state.username}")
    choice = st.sidebar.radio("Navigation", ["Dashboard", "Edit Profile", "Logout"])

    if choice == "Dashboard":
        show_dashboard()
    elif choice == "Edit Profile":
        edit_profile()
    elif choice == "Logout":
        logout_user()
else:
    choice = st.sidebar.radio("Navigation", ["Login", "Register"])
    if choice == "Login":
        login_user()
    elif choice == "Register":
        register_user()
