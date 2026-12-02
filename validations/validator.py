def check_name(name):

    if not name:
        return False

    if not name.replace(" ", "").isalpha():
        return False

    return True


def check_email(email):

    if not email:
        return False

    if "@" not in email or "." not in email:
        return False

    return True


def check_password(password):

    if not password:
        return False

    if len(password) < 6:
        return False

    return True