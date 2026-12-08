"""
login_form.py - the reusable login form: Register, Log in and Log out.
CONNECTOR: receives a UserService (users.py) and keeps the logged-in User
in st.session_state so every page can check it.
Imported by: app.py
"""

import streamlit as st

from users import UserService  # <-- connector to users.py

SESSION_KEY = "user"


def is_logged_in() -> bool:
    return SESSION_KEY in st.session_state


def current_user():
    return st.session_state.get(SESSION_KEY)


def logout_button(label: str = "Log out") -> None:
    """Call anywhere (e.g. in the sidebar). Clears the session and reruns."""
    if st.button(label):
        st.session_state.pop(SESSION_KEY, None)
        st.rerun()


def login_form(auth: UserService) -> None:
    """Centered card with two tabs: Log in / Register."""
    _, centre, _ = st.columns([1, 2, 1])
    with centre:
        st.title("🔐 Welcome")
        tab_login, tab_register = st.tabs(["Log in", "Register"])

        # ---------- LOG IN ----------
        with tab_login:
            with st.form("login_form"):  # form lets Enter submit
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Log in", use_container_width=True)
            if submitted:
                user = auth.login(username, password)
                if user:
                    st.session_state[SESSION_KEY] = user
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        # ---------- REGISTER ----------
        with tab_register:
            with st.form("register_form"):
                new_user = st.text_input("Choose a username")
                new_pass = st.text_input("Choose a password", type="password")
                confirm = st.text_input("Confirm password", type="password")
                created = st.form_submit_button("Create account", use_container_width=True)
            if created:
                if new_pass != confirm:
                    st.error("Passwords do not match.")
                else:
                    ok, message = auth.register(new_user, new_pass)
                    (st.success if ok else st.error)(message)