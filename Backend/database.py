import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()


def get_supabase_client():
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        raise ValueError("Supabase credentials are missing")

    return create_client(supabase_url, supabase_key)


def save_chat(supabase, user_id, conversation_id, message, response):
    result = supabase.table("chat_history").insert({
        "user_id": user_id,
        "conversation_id": conversation_id,
        "message": message,
        "response": response
    }).execute()

    return result


def get_chat_history(supabase, user_id, conversation_id):
    result = (
        supabase.table("chat_history")
        .select("*")
        .eq("user_id", user_id)
        .eq("conversation_id", conversation_id)
        .order("created_at", desc=False)
        .execute()
    )

    return result.data


def get_user_conversations(supabase, user_id):
    result = (
        supabase.table("chat_history")
        .select("conversation_id, message, created_at")
        .eq("user_id", user_id)
        .not_.is_("conversation_id", "null")
        .order("created_at", desc=True)
        .execute()
    )

    conversations = []
    seen_ids = set()

    for chat in result.data:
        conversation_id = chat["conversation_id"]

        if conversation_id not in seen_ids:
            seen_ids.add(conversation_id)

            conversations.append({
                "conversation_id": conversation_id,
                "title": chat["message"][:40]
            })

    return conversations