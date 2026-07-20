# 🌍 MapMyBuddy – Travel Companion Finder

MapMyBuddy is a **full-stack travel companion finder web application** that helps travellers discover and connect with people travelling on similar routes and dates.

The platform allows users to create travel plans, find matching travellers, send connection requests, communicate through chat, and coordinate journeys together.

The main objective of MapMyBuddy is to make travelling safer, more social, and cost-effective by helping users find reliable travel companions.

---

# ✨ Key Features

## 👤 User Authentication

- User registration
- Secure login/logout
- Password hashing
- Session-based authentication
- User profile management


## 🧳 Trip Management

Users can:

- Create new trips
- View planned journeys
- Edit trip details
- Delete trips

Trip information includes:

- Starting location
- Destination
- Travel date
- Budget
- Travel style


## 🤝 Smart Travel Matching

MapMyBuddy matches travellers based on:

- Same source location
- Same destination
- Same travel date


Users can:

- Discover matching travellers
- View traveller profiles
- Send travel requests


## 📨 Request & Notification System

Users can:

- Send travel companion requests
- Accept requests
- Reject requests
- View request status notifications

Chat access is available after request acceptance.


## 💬 Traveller Chat System

Connected travellers can:

- Open conversations
- Send messages
- View previous messages

Messages are stored in the database.


## 🗺️ Interactive Travel Map

The application provides a map interface where users can:

- View traveller locations
- Explore trip details
- Discover travelling users visually


## 👤 Profile Management

Users can:

- Update personal details
- Add interests
- Select travel preferences
- Upload profile pictures


---

# 🏗️ Application Architecture

MapMyBuddy follows a **Full Stack MVC Architecture**.

User

↓

Frontend
(HTML + CSS + JavaScript)

↓

Flask Application
(Python Backend)

↓

SQLAlchemy ORM

↓

SQLite Database


---

# 📂 Project Structure

MapMyBuddy

│
├── app.py
│
├── config.py
│
├── extensions.py
│
├── models/
│ ├── user.py
│ ├── trip.py
│ ├── request.py
│ ├── message.py
│ ├── notification.py
│ └── location.py
│
├── routes/
│ ├── auth_routes.py
│ ├── match_routes.py
│ └── chat_routes.py
│
├── templates/
│
├── static/
│ ├── css/
│ ├── js/
│ └── images/
│
├── migrations/
│
├── requirements.txt
│
└── .env


---

# 🛠️ Technology Stack


## Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap
- Jinja2 Templates


## Backend

- Python
- Flask Framework


## Database

- SQLite


## ORM

- Flask-SQLAlchemy
- SQLAlchemy


## Database Migration

- Flask-Migrate
- Alembic


## Authentication & Security

- Flask Sessions
- Werkzeug Security
- Password Hashing


## Environment Management

- python-dotenv


## Server Support

- Gunicorn


---

# 📦 Python Libraries Used


| Library | Purpose |
|---|---|
| Flask | Backend web framework |
| Flask-SQLAlchemy | Database integration |
| SQLAlchemy | ORM and database operations |
| Flask-Migrate | Database migration handling |
| Alembic | Migration engine |
| Werkzeug | Password security and file handling |
| Jinja2 | HTML template rendering |
| python-dotenv | Environment variables |
| Gunicorn | Production server support |
| Requests | HTTP requests |


---

# 🗄️ Database Design


MapMyBuddy uses **SQLite database with SQLAlchemy ORM**.


## Users Table

Stores:

- User ID
- Username
- Email
- Password hash
- Profile information
- Travel preferences


## Trips Table

Stores:

- User trips
- Source location
- Destination
- Travel date
- Budget
- Travel style


## Requests Table

Stores:

- Sender user
- Receiver user
- Trip reference
- Request status


## Messages Table

Stores:

- Sender
- Receiver
- Message content
- Timestamp


## Notifications Table

Stores:

- User notifications
- Request updates


## Locations Table

Stores:

- User location details
- Latitude
- Longitude


---

# 🚀 Local Installation


## 1. Clone Repository


git clone https://github.com/ashishkadam761/MapMyBuddy.git

cd MapMyBuddy


## 2. Create Virtual Environment
- python -m venv venv
## 3. Activate Environment
Windows
- venv\Scripts\activate

Linux/Mac
- source venv/bin/activate
## 4. Install Dependencies
pip install -r requirements.txt
## 5. Configure Environment Variables

Create .env file:

- SECRET_KEY=your_secret_key
## 6. Database Setup

Initialize migration:

- flask db init

Create migration:

- flask db migrate

Apply migration:

- flask db upgrade
## 7. Run Application
- python app.py

Open:

- http://localhost:5000

## 📸 Application Screenshots
## 🏠 Homepage
<img src="./static/images/UI/MapMyBuddy%20(1).png" width="700">

<img src="./static/images/UI/MapMyBuddy%20(2).png" width="700">

<img src="./static/images/UI/MapMyBuddy%20(3).png" width="700">

<img src="./static/images/UI/MapMyBuddy%20(4).png" width="700">

## 📊 Dashboard
<img src="./static/images/UI/MapMyBuddy%20(5).png" width="700">
## ➕ Create Trip
<img src="./static/images/UI/MapMyBuddy%20(6).png" width="700">

🤝 Matches
<img src="./static/images/UI/MapMyBuddy%20(7).png" width="700">

## 🔔 Notifications
<img src="./static/images/UI/MapMyBuddy%20(8).png" width="700">
## 📨 Requests
<img src="./static/images/UI/MapMyBuddy%20(9).png" width="700">
## 🗺️ Map
<img src="./static/images/UI/MapMyBuddy%20(10).png" width="700">

## 💬 Chat
<img src="./static/images/UI/MapMyBuddy%20(12).png" width="700">

## 🔐 Login / Signup
<img src="./static/images/UI/MapMyBuddy%20(13).png" width="700">


## 🎯 Learning Outcomes

Through this project, I implemented:

✅ Full-stack web development

✅ Flask backend development

✅ Database design using SQLAlchemy

✅ User authentication system

✅ CRUD operations

✅ MVC architecture

✅ Database migrations

✅ File upload handling

✅ Travel matching algorithm

✅ Request and notification workflow

✅ Database relationships

✅ Git based project management

## 🔮 Future Enhancements

Possible future improvements:

Real-time chat using Flask-SocketIO and WebSockets
Google Maps API integration
Live location tracking
AI-based travel recommendations
Cloud deployment
Mobile application
## 👨‍💻 Developer

Ashish Kadam

B.Tech Information Technology


---

