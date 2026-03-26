from flask import Blueprint, render_template, flash, session, redirect, url_for, request
from models.trip import Trip
from models.user import User
from models.request import Request
from extensions import db

# ✅ Create Blueprint
match_bp = Blueprint("match", __name__)

# ✅ Route using Blueprint (NOT app.route)
@match_bp.route("/matches")
def matches():

    # check login
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    # get current user's trips
    user_trips = Trip.query.filter_by(user_id=user_id).all()

    matches = []

    for trip in user_trips:

        same_trips = Trip.query.filter(
    Trip.user_id != user_id,
    Trip.from_location == trip.from_location,
    Trip.to_location == trip.to_location,
    Trip.date == trip.date
).all()

        for t in same_trips:
            user = User.query.get(t.user_id)

            # ✅ check if request already sent
            existing = Request.query.filter_by(
    sender_id=user_id,        # ✅ current logged-in user
    receiver_id=t.user_id,    # ✅ matched user
    trip_id=t.id              # ✅ specific trip
).first()

            matches.append({
    "trip_id": t.id,
    "user_id": t.user_id,   # ✅ ADD THIS
     "from_location": t.from_location,
    "to_location": t.to_location,
    "date": t.date,
    "budget": t.budget,
    "style": t.travel_style,
    "username": user.username,
    "age": user.age,
    "user_style": user.travel_style,
    "interests": user.interests,
    "profile_image": user.profile_image,

    "request_sent": True if existing else False,
    "request_status": existing.status if existing else None,  # NEW
    "receiver_username": user.username  # NEW, for showing who accepted/rejected
})

    return render_template("matches.html", matches=matches)



@match_bp.route("/send_request/<int:user_id>/<int:trip_id>", methods=["GET"])
def send_request(user_id, trip_id):

    current_user_id = session.get("user_id")

    if not current_user_id:
        return redirect(url_for("auth.login"))

    if current_user_id == user_id:
        flash("You cannot send request to yourself")
        return redirect(url_for("match.matches"))

    existing = Request.query.filter_by(
    sender_id=current_user_id,
    receiver_id=user_id,
    trip_id=trip_id   # 🔥 IMPORTANT FIX
).first()

    if existing:
        flash("Request already sent")
        return redirect(url_for("match.matches"))

    new_request = Request(
    sender_id=current_user_id,
    receiver_id=user_id,
    trip_id=trip_id,
    status="pending"
)

    db.session.add(new_request)
    db.session.commit()

    flash("Request sent successfully!")
    return redirect(url_for("match.matches"))



@match_bp.route("/requests")
def view_requests():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    requests = Request.query.filter_by(receiver_id=user_id).all()

    request_data = []

    for req in requests:

        sender = User.query.get(req.sender_id)
        trip = Trip.query.get(req.trip_id)

        # 🔴 MUST BE FIRST CHECK
        if trip is None or sender is None:
            continue

        request_data.append({
            "id": req.id,
            "username": sender.username,
            "age": sender.age,
            "interests": sender.interests,
            "profile_image": sender.profile_image,
            "from_location": trip.from_location,
            "to_location": trip.to_location,
            "date": trip.date,
            "status": req.status
        })

    return render_template("requests.html", requests=request_data)

@match_bp.route("/accept/<int:req_id>", methods=["POST"])
def accept_request(req_id):
    req = Request.query.get(req_id)
    req.status = "accepted"
    req.seen = False  # mark as new notification
    db.session.commit()
    return redirect(url_for("match.view_requests"))

@match_bp.route("/reject/<int:req_id>", methods=["POST"])
def reject_request(req_id):
    req = Request.query.get(req_id)
    req.status = "rejected"
    req.seen = False  # mark as new notification
    db.session.commit()
    return redirect(url_for("match.view_requests"))

@match_bp.route("/notifications")
def notifications():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    requests = Request.query.filter(
        (Request.sender_id == user_id) | (Request.receiver_id == user_id)
    ).order_by(Request.id.desc()).all()

    notifications_data = []

    for req in requests:
        sender = User.query.get(req.sender_id)
        receiver = User.query.get(req.receiver_id)
        trip = Trip.query.get(req.trip_id)

        if not trip or not sender or not receiver:
            continue

        msg = None
        name = None
        image = None

        # ✅ ONLY ACCEPTED / REJECTED
        if req.status != "pending":

            if req.sender_id == user_id:
                # I sent request → someone responded
                msg = f"{receiver.username} {req.status} your request for \"{trip.from_location} → {trip.to_location}\""
                name = receiver.username
                image = receiver.profile_image

            elif req.receiver_id == user_id:
                # I received request → I responded
                msg = f"You {req.status} request from {sender.username} for \"{trip.from_location} → {trip.to_location}\""
                name = "You"
                image = receiver.profile_image

        # ✅ ONLY APPEND IF VALID
        if msg and name:
            notifications_data.append({
                "sender_name": name,
                "profile_image": image,
                "trip": f"{trip.from_location} → {trip.to_location}",
                "status": req.status
            })

    return render_template("notifications.html", notifications=notifications_data)

@match_bp.route("/search")
def search():

    query = request.args.get("q")

    trips = Trip.query.filter(
        Trip.to_location.ilike(f"%{query}%")
    ).all()

    results = []

    for trip in trips:
        user = User.query.get(trip.user_id)

        results.append({
    "from_location": trip.from_location,
    "to_location": trip.to_location,
    "date": trip.date,
    "budget": trip.budget,
    "style": trip.travel_style,

    # ✅ ADD THIS LINE HERE
    "trip_id": trip.id,

    # USER DATA
    "user_id": user.id,
    "username": user.username,
    "profile_image": user.profile_image
})

    return render_template("search_results.html", results=results, query=query)