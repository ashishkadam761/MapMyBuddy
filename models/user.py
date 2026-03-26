from datetime import datetime
from extensions import db  # import db from extensions

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    profile_pic = db.Column(db.String(200))
    bio = db.Column(db.String(300))
    last_location = db.Column(db.String(50))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    profile_image = db.Column(db.String(100), default='default.jpg')  # default image
    age = db.Column(db.Integer, nullable=True)
    travel_style = db.Column(db.String(50), nullable=True)
    budget = db.Column(db.String(20), nullable=True)
    interests = db.Column(db.String(200), nullable=True)
    trips = db.relationship("Trip", backref="user", lazy=True)
    messages_sent = db.relationship("Message", foreign_keys='Message.sender_id', backref="sender", lazy=True)
    messages_received = db.relationship("Message", foreign_keys='Message.receiver_id', backref="receiver", lazy=True)
    requests_sent = db.relationship(
        "Request",
         foreign_keys="Request.sender_id",
         backref="sender",
         lazy=True 
    )

    requests_received = db.relationship(
        "Request",
        foreign_keys="Request.receiver_id",
        backref="receiver",
        lazy=True
    )
    notifications = db.relationship("Notification", backref="user", lazy=True)
    locations = db.relationship("Location", backref="user", lazy=True)
    
    
    
    