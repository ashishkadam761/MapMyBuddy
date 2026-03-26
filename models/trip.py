from datetime import datetime
from extensions import db

class Trip(db.Model):
    __tablename__ = "trips"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    from_location = db.Column(db.String(100))   # NEW
    to_location = db.Column(db.String(100))     # NEW
    date = db.Column(db.String(50), nullable=False)
    budget = db.Column(db.Integer)
    travel_style = db.Column(db.String(50))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    