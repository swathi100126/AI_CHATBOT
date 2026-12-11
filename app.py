import streamlit as st
import extra_streamlit_components as stx

from Backend.database import get_supabase_client
from Backend.session_manager import decrypt_session
from Frontend.login import render_login
from Frontend.chatbot import render_chatbot


# --------------------------------------------------
# 1. Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------------------------
# 2. Initialize session variables
# --------------------------------------------------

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


# --------------------------------------------------
# 3. Initialize cookie manager
# --------------------------------------------------

cookie_manager = stx.CookieManager()
cookies = cookie_manager.get_all()

if cookies is None:
    st.info("Loading login session...")
    st.stop()

encrypted_cookie = cookies.get("ai_chatbot_session")


# --------------------------------------------------
# 4. Connect to Supabase
# --------------------------------------------------

try:
    supabase = get_supabase_client()

except Exception as error:
    st.error(f"Supabase connection failed: {error}")
    st.stop()


# --------------------------------------------------
# 5. Restore login information from cookie
# --------------------------------------------------

if not st.session_state.logged_in and encrypted_cookie:

    session_data = decrypt_session(encrypted_cookie)

    if session_data:
        st.session_state.access_token = session_data["access_token"]
        st.session_state.refresh_token = session_data["refresh_token"]


# --------------------------------------------------
# 6. Display application
# --------------------------------------------------

if st.session_state.logged_in or st.session_state.access_token:

    try:
        # Restore Supabase authentication
        supabase.auth.set_session(
            st.session_state.access_token,
            st.session_state.refresh_token
        )

        # Verify the current user
        user_response = supabase.auth.get_user()
        user = user_response.user

        if not user:
            raise Exception("User session is invalid.")

        # Update user information
        st.session_state.logged_in = True
        st.session_state.user_id = user.id
        st.session_state.email = user.email

        # Get the latest tokens
        current_session = supabase.auth.get_session()

        if current_session:
            st.session_state.access_token = current_session.access_token
            st.session_state.refresh_token = current_session.refresh_token

        # Sidebar
        st.sidebar.title("AI Chatbot")

        # Logout
        if st.sidebar.button("Logout", use_container_width=True):

            try:
                supabase.auth.sign_out()
            except Exception:
                pass

            try:
                if encrypted_cookie:
                    cookie_manager.delete(
                        "ai_chatbot_session",
                        key="delete_auth_cookie"
                    )
            except Exception:
                pass

            for key, value in defaults.items():
                st.session_state[key] = value

            st.rerun()

        # Display chatbot
        render_chatbot(supabase)

    except Exception as error:

        st.warning(
            "Your login session is invalid or expired. "
            "Please log in again."
        )

        try:
            if encrypted_cookie:
                cookie_manager.delete(
                    "ai_chatbot_session",
                    key="delete_auth_cookie"
                )
        except Exception:
            pass

        for key, value in defaults.items():
            st.session_state[key] = value

        st.rerun()
else:

    # Display login and registration
    render_login(supabase, cookie_manager)