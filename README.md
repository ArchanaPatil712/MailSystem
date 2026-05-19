# MailSystem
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
* [Python 3.10+](https://www.python.org/downloads/)
* Git

## 🛠️ Installation & Setup

**1. Clone the repository:**
```bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
