import streamlit as st
import uuid

from Backend.ai_service import generate_response
from Backend.database import (
    save_chat,
    get_chat_history,
    get_user_conversations
)


def render_chatbot(supabase):

    # Create a new conversation ID if needed
    if "conversation_id" not in st.session_state:
        st.session_state.conversation_id = str(uuid.uuid4())

    st.title("AI Chatbot")
    st.write(f"Welcome, {st.session_state.email}!")

    # Sidebar: New Chat
    st.sidebar.subheader("Conversations")

    if st.sidebar.button("➕ New Chat", use_container_width=True):
        st.session_state.conversation_id = str(uuid.uuid4())
        st.rerun()

    # Sidebar: Previous conversations
    try:
        conversations = get_user_conversations(
            supabase,
            st.session_state.user_id
        )

        for conversation in conversations:
            conversation_id = conversation["conversation_id"]
            title = conversation["title"]

            if st.sidebar.button(
                title,
                key=f"conversation_{conversation_id}",
                use_container_width=True
            ):
                st.session_state.conversation_id = conversation_id
                st.rerun()

    except Exception as error:
        st.sidebar.error(f"Could not load conversations: {error}")

    # Load current conversation history
    st.subheader("Chat History")

    try:
        history = get_chat_history(
            supabase,
            st.session_state.user_id,
            st.session_state.conversation_id
        )

        for chat in history:
            st.markdown(f"You: {chat['message']}")
            st.markdown(f"AI: {chat['response']}")
            st.divider()

    except Exception as error:
        st.error(f"Could not load chat history: {error}")

    # Ask AI
    st.subheader("Ask your question")

    user_message = st.chat_input("Type your message here...")

    if user_message:
        with st.spinner("AI is thinking..."):
            try:
                ai_response = generate_response(user_message)

                save_chat(
                    supabase,
                    st.session_state.user_id,
                    st.session_state.conversation_id,
                    user_message,
                    ai_response
                )

                st.markdown(f"You: {user_message}")
                st.markdown(f"AI: {ai_response}")

            except Exception as error:
                st.error(f"Something went wrong: {error}")