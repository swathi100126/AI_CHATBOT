import streamlit as st

from Backend.ai_service import generate_response
from Backend.database import save_chat, get_chat_history


def render_chatbot(supabase):
    st.title("AI Chatbot")
    st.write(f"Welcome, {st.session_state.email}!")

    # Restore authenticated Supabase session
    supabase.auth.set_session(
        st.session_state.access_token,
        st.session_state.refresh_token
    )

    # Display previous conversations
    st.subheader("Chat History")

    try:
        history = get_chat_history(
            supabase,
            st.session_state.user_id
        )

        for chat in reversed(history):
            st.markdown(f"You: {chat['message']}")
            st.markdown(f"AI: {chat['response']}")
            st.divider()

    except Exception as error:
        st.error(f"Could not load chat history: {error}")

    # Chat input
    st.subheader("Ask your question")

    user_message = st.chat_input("Type your message here...")

    if user_message:
        with st.spinner("AI is thinking..."):
            try:
                ai_response = generate_response(user_message)

                save_chat(
                    supabase,
                    st.session_state.user_id,
                    user_message,
                    ai_response
                )

                st.markdown(f"You: {user_message}")
                st.markdown(f"AI: {ai_response}")

            except Exception as error:
                st.error(f"Something went wrong: {error}")