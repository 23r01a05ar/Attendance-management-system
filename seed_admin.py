import os
import sys
import getpass

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.infrastructure.database.database_connection import DatabaseConnection
from src.infrastructure.repositories.sqlite_auth_repository import SqliteAuthRepository
from src.application.use_cases.setup_admin_use_case import SetupAdminUseCase
from src.core.exceptions import AuthenticationError

def main():
    print("--- Admin Account Setup ---")
    db_conn = DatabaseConnection()
    auth_repo = SqliteAuthRepository(db_conn)
    setup_use_case = SetupAdminUseCase(auth_repo)

    if auth_repo.has_any_admin():
        print("Error: An admin account already exists. Setup can only be run once.")
        sys.exit(1)

    username = input("Enter new admin username: ").strip()
    if not username:
        print("Error: Username cannot be empty.")
        sys.exit(1)

    password = getpass.getpass("Enter new admin password: ")
    if not password:
        print("Error: Password cannot be empty.")
        sys.exit(1)

    confirm_password = getpass.getpass("Confirm password: ")
    if password != confirm_password:
        print("Error: Passwords do not match.")
        sys.exit(1)

    try:
        setup_use_case.execute(username, password)
        print(f"Success! Admin account '{username}' created.")
    except AuthenticationError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
