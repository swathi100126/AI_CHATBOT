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


def save_chat(supabase, user_id, message, response):
    result = supabase.table("chat_history").insert({
        "user_id": user_id,
        "message": message,
        "response": response
    }).execute()

    return result


def get_chat_history(supabase, user_id):
    result = (
        supabase.table("chat_history")
        .select("*")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .execute()
    )

    return result.data