from flask import Flask, render_template,session, redirect, url_for,request
from config import Config
from extensions import db  # import the db from extensions
from flask import request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import os



# ---------------- APP SETUP ----------------
app = Flask(__name__)
app.config.from_object(Config)

# Initialize db with the app
db.init_app(app)
from routes.auth_routes import auth
app.register_blueprint(auth)

app.secret_key = "supersecretkey"

# ---------------- IMPORT MODELS ----------------
# Import models AFTER db is initialized
from models.user import User
from models.trip import Trip
from models.request import Request
from models.message import Message
from models.notification import Notification
from models.location import Location
from routes.match_routes import match_bp
app.register_blueprint(match_bp)

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")





@app.route("/dashboard")
def dashboard():
    print("🔥 DASHBOARD HIT")
    print("Logged in user ID:", session.get("user_id"))

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.get(session["user_id"])

    if user is None:
        return redirect(url_for("auth.login"))

    trips = Trip.query.filter_by(user_id=user.id).all()

    return render_template("dashboard.html", user=user, trips=trips)



@app.route("/create-trip", methods=["GET", "POST"])
def create_trip():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        current_location = request.form.get("current_location")
        from_location = request.form.get("from_location").strip().lower()
        to_location = request.form.get("to_location").strip().lower()
        date = request.form.get("date").strip()
        budget = request.form.get("budget")
        travel_style = request.form.get("travel_style")
       
        user = User.query.get(session["user_id"])
        user.last_location = current_location
        
        new_trip = Trip(
    user_id=session["user_id"],
    from_location=from_location,
    to_location=to_location,
    date=date,
    budget=budget,
    travel_style=travel_style
)

        db.session.add(new_trip)
        db.session.commit()

        return redirect(url_for("dashboard"))

    return render_template("create_trip.html")


@app.route("/edit_trip/<int:trip_id>", methods=["GET", "POST"])
def edit_trip(trip_id):
    trip = Trip.query.get_or_404(trip_id)

    if request.method == "POST":
        trip.from_location = request.form["from_location"]
        trip.to_location = request.form["to_location"]
        trip.date = request.form["date"]
        trip.budget = request.form["budget"]
        trip.style = request.form["style"]

        db.session.commit()
        return redirect(url_for("your_trips"))

    return render_template("edit_trip.html", trip=trip)






@app.route("/matches")
def matches():
    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    # Get current user's trips
    my_trips = Trip.query.filter_by(user_id=user_id).all()

    matches = []

    for my_trip in my_trips:
        found = Trip.query.filter(
            Trip.destination == my_trip.destination,
            Trip.travel_style == my_trip.travel_style,
            Trip.user_id != user_id
        ).all()

        for trip in found:
            matches.append(trip)

    return render_template("matches.html", matches=matches)





@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.get(session["user_id"])

    if user is None:
        flash("User not found. Please login again.")
        session.pop("user_id", None)
        return redirect(url_for("auth.login"))

    if not user.profile_image:
        user.profile_image = "default.jpg"
        db.session.commit()

    return render_template(
        "profile.html",
        user=user,
        is_owner=True
    )
@app.route("/profile/<int:user_id>/<int:trip_id>")
def view_profile(user_id, trip_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.get_or_404(user_id)

    return render_template(
    "profile.html",
    user=user,
    trip_id=trip_id,
    is_owner=False
)
@app.route("/edit_profile", methods=["POST"])
def edit_profile():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = User.query.get(session["user_id"])
    if not user:
        flash("User not found")
        return redirect(url_for("auth.login"))

    # Update fields
    user.age = request.form.get("age")
    user.travel_style = request.form.get("travel_style")
    user.budget = request.form.get("budget")
    user.interests = request.form.get("interests")

    db.session.commit()
    flash("Profile updated successfully!")
    return redirect(url_for("profile"))

@app.route("/map")
def map_view():
    users = User.query.all()

    users_data = []

    for user in users:

        latest_trip = Trip.query.filter_by(user_id=user.id)\
                           .order_by(Trip.created_at.desc())\
                           .first()

        users_data.append({
    "id": user.id,
    "username": user.username,
    "location": user.last_location or "Pune",

    "trip_id": latest_trip.id if latest_trip else None,   # ✅ ADD THIS

    "from_location": latest_trip.from_location if latest_trip else "",
    "to_location": latest_trip.to_location if latest_trip else "",
    "date": latest_trip.date if latest_trip else "",
    "budget": latest_trip.budget if latest_trip else "",
    "style": latest_trip.travel_style if latest_trip else ""
})

    current_user_id = session.get("user_id")

    return render_template(
        "map.html",
        users=users_data,
        current_user_id=current_user_id
    )
@app.route("/upload_profile_pic", methods=["POST"])
def upload_profile_pic():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if "profile_pic" not in request.files:
        flash("No file selected")
        return redirect(url_for("profile"))

    file = request.files["profile_pic"]

    if file.filename == "":
        flash("No file selected")
        return redirect(url_for("profile"))

    # Secure the filename
    filename = secure_filename(file.filename)

    # Save the file
    file_path = os.path.join(app.root_path, "static/images/profile", filename)
    file.save(file_path)

    # Update user record in DB
    user = User.query.get(session["user_id"])
    user.profile_image = filename
    db.session.commit()

    flash("Profile picture updated successfully!")
    return redirect(url_for("profile"))






@app.route("/delete_trip/<int:trip_id>")
def delete_trip(trip_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    trip = Trip.query.get(trip_id)

    if trip and trip.user_id == session["user_id"]:
        db.session.delete(trip)
        db.session.commit()
        flash("Trip deleted!")

    return redirect(url_for("dashboard"))



from models.message import Message
from models.user import User
from flask import request, render_template




@app.route("/chat/<int:user_id>", methods=["GET", "POST"])
def chat_with_user(user_id):
    
    current_user_id = session.get("user_id")

    if not current_user_id:
       return redirect(url_for("auth.login"))

    current_user_id = session.get("user_id")

    # 🔹 GET the other user
    user = User.query.get(user_id)

    # 🔴 FIX: Only save message on POST
    if request.method == "POST":
        content = request.form.get("message")

        if content:
            new_message = Message(
                sender_id=current_user_id,
                receiver_id=user_id,
                content=content
            )
            db.session.add(new_message)
            db.session.commit()

        # 🔴 VERY IMPORTANT: redirect after POST (PREVENT DUPLICATE)
        return redirect(url_for("chat_with_user", user_id=user_id))

    # 🔹 GET messages between both users
    messages = Message.query.filter(
        ((Message.sender_id == current_user_id) & (Message.receiver_id == user_id)) |
        ((Message.sender_id == user_id) & (Message.receiver_id == current_user_id))
    ).order_by(Message.timestamp.asc()).all()

    return render_template(
        "chat.html",
        messages=messages,
        user=user,
        current_user_id=current_user_id
    )


@app.route("/chat")
def chat_list():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    current_user_id = session["user_id"]

    from models.request import Request
    from models.trip import Trip
    from models.user import User

    # get accepted requests (chat only allowed after accept)
    requests = Request.query.filter(
        ((Request.sender_id == current_user_id) | (Request.receiver_id == current_user_id)) &
        (Request.status == "accepted")
    ).all()

    users = []

    for req in requests:

        # identify other user
        other_user_id = req.receiver_id if req.sender_id == current_user_id else req.sender_id

        user = User.query.get(other_user_id)
        trip = Trip.query.get(req.trip_id)

        if user:
          users.append({
        "id": user.id,
        "username": user.username,
        "profile_image": user.profile_image,
        "trip": f"{trip.from_location} → {trip.to_location}" if trip else "Trip details"
    })

    return render_template("chat_list.html", users=users)
# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)
    
    
    
