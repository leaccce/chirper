Chirper 🐦

A modern, Django-based social media application featuring a custom authentication system, image sharing, and a responsive "glassmorphism" UI.

✨ Features

Custom Authentication System:

Unified Login/Signup page with tabbed interface.

Custom User Model (extending AbstractUser) with Bio and Profile Picture support.

Secure redirection logic (PRG Pattern) to prevent form resubmission errors.

"Back-button protection" to prevent access to protected pages after logout.

Dynamic Feed:

Real-time chronological post stream.

Support for rich text content and image uploads.

AJAX-free immediate feedback with Django Messages (Success/Error alerts).

Modern UI/UX:

Dark mode aesthetic with Glassmorphism design principles.

Responsive layout (Sidebar navigation, Feed, Widget area).

Interactive JavaScript for file selection previews and alert dismissal.

🛠️ Tech Stack

Backend: Django (Python)

Frontend: HTML5, CSS3, JavaScript

Database: SQLite (Default) / Easy to switch to PostgreSQL

Styling: Custom CSS with FontAwesome icons

🚀 Getting Started

Follow these instructions to get the project up and running on your local machine.

Prerequisites

Python 3.8 or higher installed.

pip (Python package manager).

Installation

Clone the repository

git clone [https://github.com/yourusername/chirper.git](https://github.com/yourusername/chirper.git)
cd chirper


Create a Virtual Environment (Recommended)

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


Install Dependencies

pip install django pillow


Apply Database Migrations

python manage.py makemigrations
python manage.py migrate


Create a Superuser (To access the Admin Panel)

python manage.py createsuperuser


Run the Server

python manage.py runserver


Access the App

Open http://127.0.0.1:8000/auth/ to log in or sign up.

Open http://127.0.0.1:8000/admin/ to manage users and posts.

📂 Project Structure

chirper/
├── manage.py
├── chirper/             # Main project configuration
│   ├── settings.py
│   └── urls.py
├── loginsignup/         # App: Custom Auth & User Model
│   ├── models.py        # Contains CustomUser
│   └── views.py         # Login/Signup logic
├── feed/                # App: Posts & Home Stream
│   ├── models.py        # Contains Post model
│   └── views.py         # Feed logic & Image handling
├── media/               # User uploaded files (images)
└── templates/           # HTML files (base.html, feed.html, etc.)


📸 Screenshots

(Add screenshots of your Login Page and Feed here)

🤝 Contributing

Contributions, issues, and feature requests are welcome!

Fork the Project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your Changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

📄 License

Distributed under the MIT License. See LICENSE for more information.
