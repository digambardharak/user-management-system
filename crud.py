from database import get_connection
import bcrypt


# CREATE → create_user()
def create_user(username, password):
    connection = get_connection()
    cursor = connection.cursor()

    # Convert password into secure hash
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    query = """
        INSERT INTO users (username, password)
        VALUES (%s, %s)
    """

    cursor.execute(query, (username, hashed_password))
    connection.commit()

    cursor.close()
    connection.close()

    return True


# using below code i check our data are stored in our database or not.
'''
create_user("testuser", "Test@123")
print("User created successfully.")
'''
# out put was "User created successfully." and data show in mysql database.
# that means That confirms our CREATE operation is working correctly

# username_exists()
def username_exists(username):
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    return user is not None



# READ   → login_user()
def login_user(username, password):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT * FROM users
        WHERE username = %s
    """

    cursor.execute(query, (username,))
    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if user:
        stored_password = user[2]

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        ):
            return user

    return None

# UPDATE → update_user()
def update_user(old_username, new_username, new_password):
    connection = get_connection()
    cursor = connection.cursor()

    hashed_password = bcrypt.hashpw(
        new_password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    query = """
        UPDATE users
        SET username = %s, password = %s
        WHERE username = %s
    """

    cursor.execute(
        query,
        (new_username, hashed_password, old_username)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return True


# DELETE → delete_user()
def delete_user(username):
    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM users WHERE username = %s"

    cursor.execute(query, (username,))
    connection.commit()

    cursor.close()
    connection.close()

    return True
