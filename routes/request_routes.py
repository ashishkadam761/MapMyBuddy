from flask import Blueprint, render_template, session
from models.request import Request
from models.user import User
from extensions import db
from flask import redirect, url_for

request_bp = Blueprint("request", __name__)

@request_bp.route("/requests")
def incoming_requests():
    user_id = session.get("user_id")

    requests = db.session.query(Request, User)\
        .join(User, Request.sender_id == User.id)\
        .filter(Request.receiver_id == user_id)\
        .all()

    return render_template("requests.html", requests=requests)



@request_bp.route("/accept-request/<int:req_id>", methods=["POST"])
def accept_request(req_id):
    req = Request.query.get(req_id)

    print("Before:", req.status)   # debug

    req.status = "accepted"

    db.session.commit()

    print("After:", req.status)   # debug

    return redirect(url_for("request.incoming_requests"))



@request_bp.route("/reject-request/<int:req_id>", methods=["POST"])
def reject_request(req_id):
    req = Request.query.get(req_id)
    req.status = "rejected"
    db.session.commit()
    return redirect(url_for("request.incoming_requests"))