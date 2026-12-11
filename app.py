import streamlit as st

from Backend.database import get_supabase_client
from Frontend.login import render_login
from Frontend.chatbot import render_chatbot


# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Initialize session variables
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "email" not in st.session_state:
    st.session_state.email = None

if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "refresh_token" not in st.session_state:
    st.session_state.refresh_token = None


# Connect to Supabase
try:
    supabase = get_supabase_client()

except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()


# Show application
if st.session_state.logged_in:

    st.sidebar.title("AI Chatbot")

    if st.sidebar.button("Logout"):

        try:
            supabase.auth.set_session(
                st.session_state.access_token,
                st.session_state.refresh_token
            )
            supabase.auth.sign_out()

        except Exception as error:
            st.warning(f"Logout issue: {error}")

        finally:
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.email = None
            st.session_state.access_token = None
            st.session_state.refresh_token = None

        st.rerun()

    render_chatbot(supabase)

else:

    render_login(supabase)
    