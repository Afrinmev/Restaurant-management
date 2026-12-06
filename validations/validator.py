def check_name(name):

    if not name:
        return False

    if not name.replace(" ", "").isalpha():
        return False

    return True


def check_email(email):

    if not email:
        return False

    if email.count("@") != 1:
        return False

    if not email.endswith("@gmail.com"):
        return False

    username = email[:-10]

    if not username:
        return False

    if username.startswith(".") or username.endswith("."):
        return False

    if ".." in username:
        return False

    if not username.replace(".", "").replace("_", "").replace("-", "").isalnum():
        return False

    return True


def check_password(password):

    if not password:
        return False

    if len(password) < 6:
        return False

    return True