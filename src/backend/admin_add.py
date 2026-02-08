import sys
from app import app
from models import db, User

def create_admin():
    print("--- Create Admin Account ---")
    username = input("Username: ")
    email = input("Email: ")
    password = input("Password: ")

    with app.app_context():
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            print(f"Error: Username '{username}' already exists.")
            return
        
        if User.query.filter_by(email=email).first():
            print(f"Error: Email '{email}' already exists.")
            return

        new_user = User(username=username, email=email, is_admin=True)
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()
        print(f"Successfully created admin user: {username}")

if __name__ == "__main__":
    create_admin()
