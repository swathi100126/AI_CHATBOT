# Register a new user
def signup_user(supabase, email, password):

    response = supabase.auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "email_redirect_to": "http://localhost:8501"
        }
    })

    return response


# Login an existing user
def login_user(supabase, email, password):

    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    return response


# Logout the current user
def logout_user(supabase):

    response = supabase.auth.sign_out()

    return response
