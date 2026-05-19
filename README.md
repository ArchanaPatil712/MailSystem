# 🚀 Automated Query Resolution System

A full-stack web application designed to streamline customer support ticketing, automate team routing, and manage query lifecycles from submission to resolution. 

## 🌟 Key Features

* **User Portal:** A clean, intuitive interface for end-users to submit support tickets.
* **Intelligent Routing:** A custom Python backend function that reads incoming messages and automatically assigns them to the correct department (e.g., Finance, Technical, HR).
* **Dedicated Workspaces:** Isolated dashboard views for different departments, ensuring teams only see tickets relevant to their expertise.
* **Centralized Admin Dashboard:** A master control panel secured with Basic Authentication for administrators to oversee, manage, and delete active queries.
* **Direct Email Replies:** Integrated SMTP automation allowing admins to reply directly to user emails from within the dashboard, automatically resolving the ticket.
* **Ticket Tracking:** Users can check the real-time status of their queries.

## 💻 Tech Stack

* **Backend:** Python, Flask, Flask-CORS, Flask-BasicAuth
* **Database:** SQLite (managed via Flask-SQLAlchemy)
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **Environment Management:** python-dotenv

## ⚙️ Prerequisites

Before you begin, ensure you have the following installed:
* Python 3.10+
* Git

## 🛠️ Installation & Setup

**1. Clone the repository:**
`git clone https://github.com/your-username/your-repo-name.git`
`cd your-repo-name`

**2. Create a virtual environment:**
*(For standard Python installations)*
`python -m venv project_env`

*(Troubleshooting for Anaconda users on Windows: If you get permission errors, force the path)*
`& "C:\Users\YourUsername\anaconda3\python.exe" -m venv project_env`

**3. Activate the environment:**
* **Windows (PowerShell):** `project_env\Scripts\activate`
* **Mac/Linux:** `source project_env/bin/activate`

*(Note: If you get a script execution error on Windows, run `Set-ExecutionPolicy Unrestricted -Scope Process` first, then try activating again).*

**4. Install dependencies:**
`pip install Flask flask-cors Flask-SQLAlchemy Flask-BasicAuth python-dotenv`

## 🚀 Running the Application

This project requires two separate terminal windows to run the backend and the frontend simultaneously.

**Terminal 1: Start the Backend (Flask API)**
Make sure your virtual environment is activated, then run:
`python app.py`
*(The backend server will start at http://127.0.0.1:5000)*

**Terminal 2: Start the Frontend (Local Web Server)**
Open a new terminal in the project directory and run:
`python -m http.server 8000`
*(The frontend will be served at http://localhost:8000)*

## 🧭 Navigation & Usage

Once both servers are running, you can access the different modules of the system:

* **Submit a Query (User Form):** http://localhost:8000
* **Admin Dashboard:** http://127.0.0.1:5000/admin (Default Login: `admin` / `password`)
* **Department Workspaces:** * Technical Team: http://127.0.0.1:5000/department/technical
  * Finance Team: http://127.0.0.1:5000/department/finance
* **Check Ticket Status:** http://127.0.0.1:5000/check-ticket

