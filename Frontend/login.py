import streamlit as st
from datetime import datetime, timedelta, timezone

from Backend.auth import signup_user, login_user
from Backend.session_manager import encrypt_session


def render_login(supabase, cookie_manager):

    st.title("AI Chatbot")
    st.subheader("Welcome! Please Login or Register")

    login_tab, signup_tab = st.tabs(["Login", "Register"])

    # LOGIN SECTION
    with login_tab:

        with st.form("login_form"):

            email = st.text_input("Email")
            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

            if login_button:

                try:
                    response = login_user(
                        supabase,
                        email,
                        password
                    )

                    if response.user and response.session:

                        access_token = response.session.access_token
                        refresh_token = response.session.refresh_token

                        st.session_state.user_id = response.user.id
                        st.session_state.email = response.user.email
                        st.session_state.access_token = access_token
                        st.session_state.refresh_token = refresh_token
                        st.session_state.logged_in = True

                        # Encrypt and save authentication session
                        encrypted_session = encrypt_session(
                            access_token,
                            refresh_token
                        )

                        cookie_manager.set(
                         "ai_chatbot_session",
                          encrypted_session,
                          expires_at=datetime.now(timezone.utc)
                          + timedelta(days=7),
                          key="save_auth_cookie"
                        )

                        st.success("Login successful!")
                        st.rerun()

                        

                    else:
                        st.error("Login failed. No valid session received.")

                except Exception as error:
                    st.error(f"Login failed: {error}")

    # REGISTRATION SECTION
    with signup_tab:

        with st.form("signup_form"):

            new_email = st.text_input("Enter Email")
            new_password = st.text_input(
                "Create Password",
                type="password"
            )

            signup_button = st.form_submit_button("Register")

            if signup_button:

                if len(new_password) < 8:
                    st.warning("Password must be at least 8 characters.")

                else:
                    try:
                        response = signup_user(
                            supabase,
                            new_email,
                            new_password
                        )

                        if response.session:
                            st.success(
                                "Registration successful! You can now log in."
                            )

                        else:
                            st.success(
                                "Registration submitted. Check your email "
                                "to confirm your account, then log in."
                            )

                    except Exception as error:
                        st.error(f"Registration failed: {error}")

