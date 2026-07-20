<<<<<<< HEAD
# 🌍 MapMyBuddy – Travel Companion Finder
=======
# ✨ MapMyBuddy – Travel Companion Finder 
>>>>>>> 4dbf2f2293f89b02d1703b28b614cba42c095282

MapMyBuddy is a **full-stack travel companion finder web application** that helps travellers discover and connect with people travelling on similar routes and dates.

<<<<<<< HEAD
The platform allows users to create travel plans, find matching travellers, send connection requests, communicate through chat, and coordinate journeys together.

The main objective of MapMyBuddy is to make travelling safer, more social, and cost-effective by helping users find reliable travel companions.
=======
This project demonstrates **real-world full-stack development **.
>>>>>>> 4dbf2f2293f89b02d1703b28b614cba42c095282

---

# ✨ Key Features

<<<<<<< HEAD
## 👤 User Authentication

- User registration
- Secure login/logout
- Password hashing
- Session-based authentication
- User profile management
=======
- 👤 Secure user authentication system  
- 🧭 Create and manage travel trips  
- 🤝 Smart trip matching algorithm  
- 💬 Real-time chat between travellers  
- 📨 Trip requests & notifications system  
- 🗺️ Interactive map integration    
- 🔒 Production-ready architecture  
>>>>>>> 4dbf2f2293f89b02d1703b28b614cba42c095282

---

## 🧳 Trip Management

Users can:

<<<<<<< HEAD
- Create new trips
- View their planned journeys
- Edit trip details
- Delete trips
=======
**Client → Flask Server → Database → User
>>>>>>> 4dbf2f2293f89b02d1703b28b614cba42c095282

Trip details include:

- Starting location
- Destination
- Travel date
- Budget
- Travel style

---

## 🤝 Smart Travel Matching

MapMyBuddy matches travellers based on:

- Same source location
- Same destination
- Same travel date

Users can:

- Discover matching travellers
- View traveller profiles
- Send travel requests

---

## 📨 Request & Notification System

Users can:

- Send travel companion requests
- Accept requests
- Reject requests
- View request status notifications

Chat access is enabled after successful request acceptance.

---

## 💬 Traveller Chat System

Connected travellers can:

- Open conversations
- Send messages
- View previous conversations

Messages are stored in the database for future access.

---

## 🗺️ Interactive Travel Map

The application provides a map interface where users can:

- View traveller locations
- Explore trip details
- Discover nearby travelling users visually

---

## 👤 Profile Management

Users can:

- Update personal details
- Add interests
- Select travel preferences
- Upload profile pictures

---

# 🏗️ Application Architecture

MapMyBuddy follows a **Full Stack MVC Architecture**.

```
User
 |
 |
Frontend
(HTML + CSS + JavaScript)
 |
 |
Flask Application
(Python Backend)
 |
 |
SQLAlchemy ORM
 |
 |
SQLite Database
```

---

# 📂 Project Structure

```
MapMyBuddy

│
├── app.py                    # Main Flask application
│
├── config.py                 # Application configuration
│
├── extensions.py             # Database and migration setup
│
├── models/                   # Database models
│   ├── user.py
│   ├── trip.py
│   ├── request.py
│   ├── message.py
│   ├── notification.py
│   └── location.py
│
├── routes/                   # Application routes
│   ├── auth_routes.py
│   ├── match_routes.py
│   └── chat_routes.py
│
├── templates/                # HTML templates
│
├── static/
│   ├── css/                 # CSS files
│   ├── js/                  # JavaScript files
│   └── images/              # Application images
│
├── migrations/              # Database migration files
│
├── requirements.txt         # Python dependencies
│
└── .env                     # Environment variables
```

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
| python-dotenv | Environment variable management |
| Gunicorn | Production WSGI server |
| Requests | HTTP request handling |

---

# 🗄️ Database Design

MapMyBuddy uses SQLite with SQLAlchemy ORM.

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

- User trip details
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

```bash
git clone https://github.com/YOUR_USERNAME/MapMyBuddy.git

cd MapMyBuddy
```


## 2. Create Virtual Environment

```bash
python -m venv venv
```


## 3. Activate Virtual Environment


### Windows

```bash
venv\Scripts\activate
```


### Linux/Mac

```bash
source venv/bin/activate
```


## 4. Install Dependencies

```bash
pip install -r requirements.txt
```


## 5. Configure Environment Variables

Create a `.env` file:

```
SECRET_KEY=your_secret_key
```


## 6. Database Setup

Initialize migration:

```bash
flask db init
```


Create migration:

```bash
flask db migrate
```


Apply migration:

```bash
flask db upgrade
```


## 7. Run Application

```bash
python app.py
```


Open in browser:

```
http://localhost:5000
```

---

# 📸 Application Screenshots


## 🏠 Homepage

<<<<<<< HEAD
![Homepage](static/images/UI/MapMyBuddy%20(1).png)

![Homepage](static/images/UI/MapMyBuddy%20(2).png)

![Homepage](static/images/UI/MapMyBuddy%20(3).png)

![Homepage](static/images/UI/MapMyBuddy%20(4).png)


---

## 📊 Dashboard

![Dashboard](static/images/UI/MapMyBuddy%20(5).png)


---

## ➕ Create Trip

![Create Trip](static/images/UI/MapMyBuddy%20(6).png)


---

## 🤝 Matches

![Matches](static/images/UI/MapMyBuddy%20(7).png)


---

## 🔔 Notifications

![Notifications](static/images/UI/MapMyBuddy%20(8).png)


---

## 📨 Requests

![Requests](static/images/UI/MapMyBuddy%20(9).png)


---

## 🗺️ Map

![Map](static/images/UI/MapMyBuddy%20(10).png)


---

## 💬 Chat

![Chat](static/images/UI/MapMyBuddy%20(12).png)


---

## 🔐 Login / Signup

![Authentication](static/images/UI/MapMyBuddy%20(13).png)


---

# 🎯 Learning Outcomes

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


---

# 🔮 Future Enhancements

Possible future improvements:

- Real-time chat using Flask-SocketIO and WebSockets
- Google Maps API integration
- Live location tracking
- AI-based travel recommendations
- Cloud deployment
- Mobile application


---

# 👨‍💻 Developer

**Ashish Kadam**

B.Tech Information Technology
=======
-------------------Made by Ashish Kadam
>>>>>>> 4dbf2f2293f89b02d1703b28b614cba42c095282
