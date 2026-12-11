import streamlit as st

from Backend.auth import signup_user, login_user


def render_login(supabase):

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

                        st.session_state.user_id = response.user.id
                        st.session_state.email = response.user.email
                        st.session_state.access_token = response.session.access_token
                        st.session_state.logged_in = True

                        st.success("Login successful!")
                        st.rerun()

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
                            st.success("Registration successful! You can now log in.")

                        else:
                            st.success(
                                "Registration submitted. Check your email "
                                "to confirm your account, then log in."
                            )

                    except Exception as error:
                        st.error(f"Registration failed: {error}")
                        