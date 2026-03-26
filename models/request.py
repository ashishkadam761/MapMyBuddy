from extensions import db

class Request(db.Model):
    __tablename__ = "requests"

    id = db.Column(db.Integer, primary_key=True)

    sender_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    trip_id = db.Column(db.Integer, db.ForeignKey("trips.id"), nullable=True)
    status = db.Column(db.String(20), default="pending")
    seen = db.Column(db.Boolean, default=False)  # new