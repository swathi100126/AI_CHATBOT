import os
import json

from dotenv import load_dotenv
from cryptography.fernet import Fernet, InvalidToken

load_dotenv()


def get_encryption():
    key = os.getenv("SESSION_ENCRYPTION_KEY")

    if not key:
        raise ValueError("Session encryption key is missing")

    return Fernet(key.encode())


def encrypt_session(access_token, refresh_token):

    if not access_token or not refresh_token:
        raise ValueError("Authentication tokens are missing")

    session_data = {
        "access_token": access_token,
        "refresh_token": refresh_token
    }

    encrypted_data = get_encryption().encrypt(
        json.dumps(session_data).encode()
    )

    return encrypted_data.decode()


def decrypt_session(encrypted_data):

    if not encrypted_data:
        return None

    try:
        decrypted_data = get_encryption().decrypt(
            encrypted_data.encode()
        )

        session_data = json.loads(decrypted_data.decode())

        if not session_data.get("access_token"):
            return None

        if not session_data.get("refresh_token"):
            return None

        return session_data

    except (InvalidToken, ValueError, TypeError, json.JSONDecodeError):
        return None