def authenticate_user(username: str, password: str):

    if username == "admin" and password == "admin123":
        return {
            "authenticated": True,
            "message": "Login successful"
        }

    return {
        "authenticated": False,
        "message": "Invalid credentials"
    }