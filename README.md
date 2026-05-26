# Smart_Piligrim

🛕 Smart Pilgrim – Smart Darshan & AI-Based Crowd Management Platform

🚀 Live Demo: http://13.51.199.189/

📌 Project Overview

Smart Pilgrim is an AI-powered pilgrimage management platform designed to streamline temple darshan experiences through smart bookings, crowd prediction, and real-time monitoring systems.

The platform enhances visitor convenience and safety by integrating OTP-based verification, AI crowd analytics, emergency management, and temple administration modules for efficient pilgrimage site management.

🎯 Objectives
🛕 Simplify temple darshan booking and registration
🤖 Predict and manage crowd density using AI analytics
📊 Enable real-time monitoring for temple authorities
🚨 Improve visitor safety with verification and emergency modules
✨ Key Features
🎫 Smart darshan booking system
📱 OTP-based user verification
🤖 AI-powered crowd prediction and analytics
📊 Real-time management dashboard
🚨 Safety and emergency management module
🏛️ Temple registration and contribution management
🔐 Secure authentication and user dashboard
☁️ AWS EC2 deployment support
🏗️ System Architecture
👤 User Layer
Register/Login securely
Book darshan slots online
Access profile and dashboard services
🏛️ Temple Management Layer
Manage bookings and registrations
Monitor crowd analytics and pilgrim flow
Handle contributions and temple activities
🚨 Safety & Verification Layer
OTP verification and validation
Emergency and safety monitoring
Crowd management administration
💻 Tech Stack
🎨 Frontend
HTML
CSS
JavaScript
⚙️ Backend
Python
Django
🤖 AI & Analytics
Machine Learning
Predictive Crowd Analytics
🗄️ Database
SQLite
☁️ Tools & Deployment
AWS EC2
Git & GitHub
VS Code
📂 Project Structure
Smart_Piligrim/
│
├── accounts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   │
│   ├── templates/
│   │   └── accounts/
│   │       ├── login.html
│   │       ├── signup.html
│   │       ├── profile.html
│   │       ├── user_dashboard.html
│   │       ├── verify_otp.html
│   │       ├── verify_success.html
│   │       └── verify_failed.html
│
├── bookings/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── contributions/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── management/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── registration/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── safety/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── temples/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   ├── css/
│   └── images/
│
├── templates/
│   ├── base1.html
│   ├── base2.html
│   └── landing.html
│
├── db.sqlite3
├── manage.py
├── req.txt
├── seed.py
└── README.md

⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/Myhfuz88Sk/Smart_Piligrim.git
cd Smart_Piligrim
2️⃣ Create Virtual Environment
python -m venv venv
3️⃣ Activate Environment
Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate
4️⃣ Install Dependencies
pip install -r req.txt
5️⃣ Apply Migrations
python manage.py migrate
6️⃣ Run Server
python manage.py runserver
🌐 Usage
Open: http://127.0.0.1:8000/
Register/Login
Book darshan slots
Access dashboard and management features
🚀 Deployment

The project can be deployed using AWS EC2 Instance

🔗 Repository:
Smart_Piligrim Repository

📊 Expected Outcomes
📈 Efficient pilgrimage crowd management
🎯 Reduced waiting time for devotees
🚨 Improved safety and emergency handling
🤖 Enhanced visitor experience using AI-driven insights
🔮 Future Enhancements
📱 Mobile application integration
🌐 Multi-language support
🛰️ Real-time IoT crowd monitoring
🤖 Advanced AI forecasting dashboard
👨‍💻 Contributors
Myhfuz
Team Members
📜 License

This project is developed for academic and research purposes.
