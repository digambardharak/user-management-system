import streamlit as st
from crud import (
    create_user,
    username_exists,
    login_user,
    update_user,
    delete_user
)

from validation import validate_username, validate_password, passwords_match

# Initialize login session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = None

# -----------------------------
# Main Application Title
# -----------------------------
st.title("User Management System")


# -----------------------------
# Sidebar Navigation
# -----------------------------
page = st.sidebar.selectbox(
    "Menu",
    ["Signup", "Login"]
)


# =========================================================
# SIGNUP PAGE
# =========================================================
if page == "Signup":

    st.subheader("Signup")

    # Signup Form
    with st.form("signup_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        retyped_password = st.text_input(
            "Retype Password",
            type="password"
        )

        signup_button = st.form_submit_button("Signup")


    # Process Signup
    if signup_button:

        # Check username length
        username_valid, username_message = validate_username(username)

        if not username_valid:
            st.warning(username_message)

        # Check username uniqueness
        elif username_exists(username):
            st.warning(
                "Username already exists. Please choose another username."
            )

        else:

            # Check password strength
            password_valid, password_message = validate_password(password)

            if not password_valid:
                st.warning(password_message)

            else:

                # Check both passwords match
                passwords_valid, passwords_message = passwords_match(
                    password,
                    retyped_password
                )

                if not passwords_valid:
                    st.warning(passwords_message)

                else:

                    # CREATE user in MySQL
                    create_user(username, password)

                    st.success("Account created successfully!")


# =========================================================
# LOGIN PAGE
# =========================================================
elif page == "Login":

    st.subheader("Login")

    username = st.text_input(
        "Username",
        key="login_username"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    login_button = st.button("Login")


    # Process Login
    if login_button:

        # Check whether username exists
        if not username_exists(username):

            st.error("Username does not exist")

        else:

            # Check username + password
            user = login_user(username, password)

            if user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Incorrect password")


# =========================================================
# WELCOME PAGE
# =========================================================

if st.session_state.logged_in:

    st.subheader(f"Welcome, {st.session_state.username}!")

    option = st.radio(
        "Account Options",
        ["Update Account", "Delete Account", "Logout"]
    )

    # -------------------------
    # UPDATE ACCOUNT
    # -------------------------
    if option == "Update Account":

        new_username = st.text_input(
            "New Username",
            value=st.session_state.username
        )

        new_password = st.text_input(
            "New Password",
            type="password"
        )

        retype_password = st.text_input(
            "Retype New Password",
            type="password"
        )

        if st.button("Update Account"):

            username_valid, username_message = validate_username(
                new_username
            )

            password_valid, password_message = validate_password(
                new_password
            )

            passwords_valid, passwords_message = passwords_match(
                new_password,
                retype_password
            )

            if not username_valid:
                st.warning(username_message)

            elif (
                new_username != st.session_state.username
                and username_exists(new_username)
            ):
                st.warning("Username already exists.")

            elif not password_valid:
                st.warning(password_message)

            elif not passwords_valid:
                st.warning(passwords_message)

            else:

                update_user(
                    st.session_state.username,
                    new_username,
                    new_password
                )

                st.session_state.username = new_username

                st.success("Account updated successfully!")

    # -------------------------
    # DELETE ACCOUNT
    # -------------------------
    elif option == "Delete Account":

        st.warning(
            "Are you sure you want to delete your account?"
        )

        confirm = st.checkbox(
            "Yes, I want to permanently delete my account."
        )

        if st.button("Delete Account"):

            if confirm:

                delete_user(st.session_state.username)

                st.session_state.logged_in = False
                st.session_state.username = None

                st.success("Account deleted successfully.")

            else:
                st.warning("Please confirm account deletion.")

    # -------------------------
    # LOGOUT
    # -------------------------
    elif option == "Logout":

        if st.button("Logout"):

            st.session_state.logged_in = False
            st.session_state.username = None

            st.rerun()