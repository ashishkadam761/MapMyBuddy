# routes/chat_routes.py
from flask import Blueprint,render_template, request, session, redirect, url_for, jsonify
from models.user import User
from models.message import Message
from extensions import db
from models.request import Request

chat_bp = Blueprint("chat", __name__)

# Chat home: list of conversations
@chat_bp.route("/chat")
def chat_home():
    from models.user import User
    from models.trip import Trip   # ✅ ADD THIS

    # ✅ login check
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login"))

    # ✅ get accepted requests
    requests = Request.query.filter(
        ((Request.sender_id == user_id) | (Request.receiver_id == user_id)) &
        (Request.status == "accepted")
    ).all()

    chat_users = []

    for req in requests:
        # get other user
        other_user_id = req.receiver_id if req.sender_id == user_id else req.sender_id
        user = User.query.get(other_user_id)

        trip = Trip.query.get(req.trip_id)

        # safety check
        if user and trip:
            chat_users.append({
                "user": user,
                "trip": f"{trip.from_location} → {trip.to_location}"
            })

    return render_template("chat_list.html", chat_users=chat_users)


# Chat with a specific user
@chat_bp.route("/chat/<int:other_user_id>")
def chat_with_user(other_user_id):
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login"))

    messages = Message.query.filter(
        ((Message.sender_id==user_id) & (Message.receiver_id==other_user_id)) |
        ((Message.sender_id==other_user_id) & (Message.receiver_id==user_id))
    ).order_by(Message.timestamp).all()

    other_user = User.query.get(other_user_id)
    return render_template(
    "chat.html",
    messages=messages,
    other_user=other_user,
    current_user_id=user_id
)

# Send a message (AJAX)
@chat_bp.route("/send_message", methods=["POST"])
def send_message():
    user_id = session.get("user_id")
    receiver_id = request.form.get("receiver_id")
    content = request.form.get("content")

    new_msg = Message(sender_id=user_id, receiver_id=receiver_id, content=content)
    db.session.add(new_msg)
    db.session.commit()

    return jsonify({
        "sender_id": user_id,
        "receiver_id": receiver_id,
        "content": content,
        "timestamp": new_msg.timestamp.strftime("%Y-%m-%d %H:%M:%S")
    })
    