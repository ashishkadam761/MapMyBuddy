# ✨ MapMyBuddy – Travel Companion Finder (AWS Deployed)

MapMyBuddy is a **full-stack cloud deployed travel companion platform** that helps users find people travelling on the same route and date, connect with them, chat, and plan trips together.

This project demonstrates **real-world full-stack development + AWS cloud deployment + DevOps basics**.

---

## 🌍 Key Highlights

- 👤 Secure user authentication system  
- 🧭 Create and manage travel trips  
- 🤝 Smart trip matching algorithm  
- 💬 Real-time chat between travellers  
- 📨 Trip requests & notifications system  
- 🗺️ Interactive map integration  
- ☁️ Deployed on AWS EC2 cloud server  
- 🔒 Production-ready architecture  

---

## 🏗️ System Architecture

The application follows a **full-stack MVC architecture**.

**Client → Flask Server → Database → AWS Cloud**

Architecture Goals:

- Clean project structure  
- Scalable deployment ready  
- Production-style backend setup  
- Cloud hosting using AWS EC2 Linux server  

---

## 🛠️ Tech Stack

### 💻 Frontend
- HTML5  
- CSS3  
- JavaScript  
- Bootstrap  

### ⚙️ Backend
- Python  
- Flask Web Framework  
- Jinja Templates  

### 🗄️ Database
- SQLite  

### ☁️ Cloud & DevOps
- AWS EC2 (Ubuntu Server)  
- Linux Server Setup  
- Git & GitHub  
- SSH Deployment  

---

## 🚀 Core Features

### 👤 Authentication Module
- User Registration  
- Secure Login / Logout  
- Session Management  

### 🧭 Trip Management Module
- Create Trips  
- Edit / Delete Trips  
- Dashboard to manage trips  

### 🤝 Matching Module
- Finds travellers with same:
  - Source location  
  - Destination  
  - Travel date  

### 💬 Chat Module
- Send and receive messages  
- Chat with matched travellers  

### 📨 Requests & Notifications
- Send trip requests  
- Accept / Reject requests  
- Notification center  

### 🗺️ Map Integration
- View travel routes on map  
- Visual route experience  

---## 📷 Screenshots / App Preview

Here’s a visual overview of the key functionalities in **MapMyBuddy**:

---

### 🏠 Homepage
The landing page where users can navigate to all features, view announcements, and access the app menu.

![Homepage](<static/images/UI/MapMyBuddy (1).png>)
![Homepage](<static/images/UI/MapMyBuddy (2).png>)
![Homepage](<static/images/UI/MapMyBuddy (3).png>)
![Homepage](<static/images/UI/MapMyBuddy (4).png>)

---

### 📊 Dashboard
Central hub showing your trips, pending requests, and notifications at a glance.

![Dashboard](<static/images/UI/MapMyBuddy (5).png>)

---

### ➕ Create Trip
Interface to plan a new journey, select source/destination, date, and preferences.

![Create Trip](<static/images/UI/MapMyBuddy (6).png>)

---

### 🤝 Matches
View potential travel companions and suggested trips matching your criteria.

![Matches](<static/images/UI/MapMyBuddy (7).png>)

---

### 🔔 Notifications
Keep track of requests, acceptances, and other important app updates.

![Notifications](<static/images/UI/MapMyBuddy (8).png>)

---

### 📄 Check Requests
See all incoming connection requests from other users and respond accordingly.

![Check Requests](<static/images/UI/MapMyBuddy (9).png>)

---

### 🗺️ Map
Interactive map showing your trips, destinations, and matched users.

![Map](<static/images/UI/MapMyBuddy (10).png>)

---
### 📄Chat
Chat with the buddies who accepte your request as per your matching journey details

![Sign In](<static/images/UI/MapMyBuddy (12).png>)

### 🔑 Sign In / Sign Up
Authentication pages for secure login and new user registration.

![Sign In](<static/images/UI/MapMyBuddy (13).png>)

⚙️ Local Setup Guide

1.Clone the repository:

git clone https://github.com/YOUR_USERNAME/MapMyBuddy.git
cd MapMyBuddy

2.Create virtual environment:

python -m venv venv

3.Activate environment:

Windows:
venv\Scripts\activate
Linux/Mac:
source venv/bin/activate

4.Install dependencies:

pip install -r requirements.txt

5.Run the application:

python app.py

6.Open in browser:

http://localhost:5000
---
☁️ AWS Deployment

1.This project is deployed using:

AWS EC2 Ubuntu Server
SSH remote deployment
Linux server configuration

2.Deployment includes:

Server setup
Security groups configuration
Git-based deployment
Flask app hosting

---
🎯 Learning Outcomes

This project demonstrates:

Full-stack web development
Cloud deployment on AWS
Linux server management
DevOps fundamentals
Real-world application architecture



-------------------Made by Ashish Kadam