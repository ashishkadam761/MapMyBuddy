# create_user.py
from app import app, db
from models.user import User

with app.app_context():
    test_user = User(
        username="ashish",
        email="ashish@example.com",
        password_hash="123",
        profile_image="default.jpg"
    )
    db.session.add(test_user)
    db.session.commit()
    print("Test user created with ID:", test_user.id)