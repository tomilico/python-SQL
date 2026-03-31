#    all of our imports
import sqlite3
from audioop import add


#1. Setup / initialize database
def get_connection(db_name):
    try:
        return sqlite3.connect(db_name)
    except Exception as e:
        print(f"Error: {e}")
        raise e

#2. Create a table in the database
def create_table(connection):
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT UNIQUE
    )
    """
    try:
        with connection:
            connection.execute(query)
        print("Table created successfully")
    except Exception as e:
        print(f"Error: {e}")

#3. Add users to database
def insert_user(connection, name:str, age:int, email:str):
    query = """
            INSERT INTO users (name,age,email) VALUES (?,?,?)"""
    try:
        with connection:
            connection.execute(query, (name, age, email))
        print(f"User {name} successfully")
    except Exception as e:
        print(f"Error: {e}")

#4. Query all users in database
def fetch_user(connection, condition:str = None)->list[tuple]:#(josh, 27, email)
    query = """SELECT * FROM users"""
    if condition:
        query += f" WHERE {condition}"

    try:
        with connection:
            rows = connection.execute(query).fetchall()
            return rows
    except Exception as e:
        print(f"Error: {e}")

#5. Delete user from the database
def delete_user(connection, user_id:int):
    query = f"""DELETE FROM users WHERE id = ?"""
    try:
        with connection:
            connection.execute(query, (user_id))
        print(f"User {user_id} successfully deleted")
    except Exception as e:
        print(f"Error: {e}")

#6. Update an existing user
def update_user(connection, user_id:int, email:str):
    query = f"""UPDATE users SET email = ? WHERE id = ?"""
    try:
        with connection:
            connection.execute(query, (email, user_id))
            print(f"User {user_id} successfully updated")
    except Exception as e:
        print(f"Error: {e}")

#7. Add multiple users
def insert_users(connection, users:list[tuple[str,int,str]]):
    query = """ INSERT INTO users (name,age,email) VALUES (?,?,?)"""
    try:
        with connection:
            connection.executemany(query, users)
        print(f"{len(users)} users successfully inserted")
    except Exception as e:
        print(f"Error: {e}")


#   main function wrapper
def main():
    connection = get_connection("database.db")

    try:
        create_table(connection)

        start = input("Enter option (ADD,DELETE,UPDATE,SEARCH, ADD MANY)").lower()
        if start == 'add':
            name = input("Enter name ")
            age = int(input("Enter age "))
            email = input("Enter email ")
            insert_user(connection, name, age, email)

        elif start == 'search':
            print("All Users: ")
            for user in fetch_user(connection):
                print(user)

        elif start == 'delete':
            user_id = input("Enter user id ")
            delete_user(connection, user_id)

        elif start == 'update':
            user_id = input("Enter user id ")
            email = input("Enter new email ")
            update_user(connection, user_id, email)

        elif start == 'many':
            users = [("Chandler",29,"friends@none.com"),
                     ("Truman",37,"truman@show.com"),
                     ("olga",99,"oldgranny@old.com")]
            insert_users(connection, users)




    finally:
        connection.close()


if __name__ == "__main__":
    main()