import streamlit as st
import extra_streamlit_components as stx

from Backend.database import get_supabase_client
from Backend.session_manager import (
    encrypt_session,
    decrypt_session
)
from Frontend.login import render_login
from Frontend.chatbot import render_chatbot


st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Initialize cookie manager
cookie_manager = stx.CookieManager()
cookies = cookie_manager.get_all()

if cookies is None:
    st.info("Loading login session...")
    st.stop()

encrypted_cookie = cookies.get("ai_chatbot_session")

st.write(
    "Persistent login cookie detected:",
    "Yes" if encrypted_cookie else "No"
)


# Initialize session variables
defaults = {
    "logged_in": False,
    "user_id": None,
    "email": None,
    "access_token": None,
    "refresh_token": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Connect to Supabase
try:
    supabase = get_supabase_client()

except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()


# Restore login from browser cookie
if not st.session_state.logged_in:

    

    if encrypted_cookie:

        session_data = decrypt_session(encrypted_cookie)

        if session_data:

            try:
                supabase.auth.set_session(
                    session_data["access_token"],
                    session_data["refresh_token"]
                )

                user_response = supabase.auth.get_user()
                user = user_response.user
                current_session = supabase.auth.get_session()

                if user and current_session:

                    st.session_state.logged_in = True
                    st.session_state.user_id = user.id
                    st.session_state.email = user.email
                    st.session_state.access_token = (
                        current_session.access_token
                    )
                    st.session_state.refresh_token = (
                        current_session.refresh_token
                    )

            except Exception:
                cookie_manager.delete(
                    "ai_chatbot_session",
                    key="delete_auth_cookie"
                )


# Display application
if st.session_state.logged_in:

    try:
        # Restore Supabase session for this Streamlit run
        supabase.auth.set_session(
            st.session_state.access_token,
            st.session_state.refresh_token
        )

        st.sidebar.title("AI Chatbot")

        if st.sidebar.button("Logout"):

            try:
                supabase.auth.sign_out()
            except Exception:
                pass

            cookie_manager.delete(
                "ai_chatbot_session",
                key="delete_auth_cookie"
            )

            for key, value in defaults.items():
                st.session_state[key] = value

            st.rerun()

        render_chatbot(supabase)

    except Exception as error:
        st.error(f"Session error: {error}")

else:

    render_login(supabase,cookie_manager)
    


    