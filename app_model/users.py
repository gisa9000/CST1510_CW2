import sqlite3
import bcrypt


# Hash a password
def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)

    return hashed.decode("utf-8")


# Check whether a password matches its hash
def is_valid_hash(password, hashed):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# Add a user to the database
def add_user(conn, username, password_hash, role="user"):
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role)
    )

    conn.commit()


# Find a specific user
def get_user(conn, username):
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    return cur.fetchone()


# Retrieve all users
def get_all_users(conn):
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    return cur.fetchall()


# Change a user's role
def update_role(conn, username, new_role):
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username)
    )

    conn.commit()


# Delete a user
def delete_user(conn, username):
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()


# Register a new user
def register_user(conn, username, password):
    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    try:
        add_user(conn, username, generate_hash(password))

    except sqlite3.IntegrityError:
        return False, "That username is already taken."

    return True, "Registered. You can log in now."


# Log in an existing user
def login_user(conn, username, password):
    user = get_user(conn, username.strip())

    if user is not None and is_valid_hash(password, user[2]):
        return True, "Welcome back!"

    return False, "Wrong username or password."


# Move users from users.txt into the database
def migrate_users_file(conn, path):
    if not path.exists():
        return 0

    added = 0

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            if not line.strip():
                continue

            name, password_hash = line.strip().split(",", 1)

            if get_user(conn, name) is None:

                add_user(conn, name, password_hash)

                added += 1

    return added