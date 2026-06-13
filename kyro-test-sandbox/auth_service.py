import hashlib

def hash_password(user_input):
    password_hash = hashlib.md5(user_input.encode()).hexdigest()
    return password_hash