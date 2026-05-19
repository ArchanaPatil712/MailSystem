import os
import smtplib
from email.message import EmailMessage
from flask import Flask, render_template, request, flash, redirect, url_for, Response
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from functools import wraps

# 1. Load secret variables
load_dotenv()

app = Flask(__name__)
app.secret_key = "super_secret_key_for_flash_messages"

# 2. Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///queries.db'
db = SQLAlchemy(app)

class Query(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    message = db.Column(db.Text)
    department = db.Column(db.String(50))

DEPARTMENT_EMAILS = {
    "finance": "finance@yourcompany.com",
    "technical": "tech@yourcompany.com",
    "hr": "hr@yourcompany.com"
}

def classify_message(text):
    text = text.lower()
    if any(word in text for word in ["pay", "refund", "invoice", "money"]):
        return "finance"
    elif any(word in text for word in ["hire", "job", "interview", "career"]):
        return "hr"
    return "technical"

def send_email(user_name, user_email, department, message_body):
    system_email = os.getenv("SYSTEM_EMAIL")
    system_password = os.getenv("SYSTEM_PASSWORD")
    target_email = DEPARTMENT_EMAILS[department]

    msg = EmailMessage()
    msg.set_content(f"New query from {user_name}:\n\n{message_body}")
    
    msg['Subject'] = f"New Query routing to: {department.upper()}"
    msg['From'] = system_email
    msg['To'] = target_email
    msg.add_header('Reply-To', user_email) 

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(system_email, system_password)
        smtp.send_message(msg)

# ==========================================
# SECURITY BOUNCERS (Must be above the routes)
# ==========================================

# --- ADMIN BOUNCER ---
def check_auth(username, password):
    return username == os.getenv("ADMIN_USERNAME") and password == os.getenv("ADMIN_PASSWORD")

def authenticate():
    return Response(
        'Could not verify your access level for that URL.\nYou have to login with proper credentials', 401,
        {'WWW-Authenticate': 'Basic realm="Admin Login Required"'})

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated

# --- DEPARTMENT BOUNCER ---
def requires_dept_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        dept_name = kwargs.get('dept_name') 
        env_var_name = f"{dept_name.upper()}_PASSWORD"
        expected_password = os.getenv(env_var_name)
        
        auth = request.authorization
        
        if not auth or not (auth.username == dept_name and auth.password == expected_password):
            return Response(
                f'Access Denied. Please log in to the {dept_name.upper()} workspace. Username is "{dept_name}".', 401,
                {'WWW-Authenticate': f'Basic realm="{dept_name.upper()} Department Login"'})
                
        return f(*args, **kwargs)
    return decorated


# ==========================================
# WEB ROUTES
# ==========================================

# --- 1. USER SUBMISSION FORM ---
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_name = request.form['name']
        user_email = request.form['email']
        user_message = request.form['message']

        department = classify_message(user_message)

        new_query = Query(name=user_name, email=user_email, message=user_message, department=department)
        db.session.add(new_query)
        db.session.commit()

        try:
            send_email(user_name, user_email, department, user_message)
            flash(f"Success! Your message was routed to the {department} department.")
        except Exception as e:
            flash("Message saved, but our email server is currently busy.")
            print(f"Email error: {e}") 

    return render_template('index.html')

# --- 2. ADMIN DASHBOARD ---
@app.route('/admin')
@requires_auth 
def admin_dashboard():
    all_queries = Query.query.order_by(Query.id.desc()).all()
    return render_template('admin.html', queries=all_queries)

@app.route('/delete/<int:id>', methods=['POST'])
@requires_auth
def delete_query(id):
    query_to_delete = Query.query.get_or_404(id)
    try:
        db.session.delete(query_to_delete)
        db.session.commit()
        flash("Query deleted successfully!")
    except Exception as e:
        flash("There was a problem deleting that query.")
    return redirect(url_for('admin_dashboard'))

# --- 3. DEPARTMENT WORKSPACE ---
@app.route('/department/<dept_name>')
@requires_dept_auth 
def department_dashboard(dept_name):
    valid_departments = ['finance', 'hr', 'technical']
    if dept_name not in valid_departments:
        return "Invalid Department", 404

    dept_queries = Query.query.filter_by(department=dept_name).order_by(Query.id.desc()).all()
    return render_template('department.html', queries=dept_queries, department=dept_name.upper())

# --- 4. IN-APP REPLY PAGE ---
@app.route('/department/<dept_name>/reply/<int:ticket_id>', methods=['GET', 'POST'])
@requires_dept_auth 
def reply_to_ticket(dept_name, ticket_id):
    query = Query.query.get_or_404(ticket_id)
    
    if request.method == 'POST':
        reply_text = request.form['reply_message']
        
        system_email = os.getenv("SYSTEM_EMAIL")
        system_password = os.getenv("SYSTEM_PASSWORD")
        
        msg = EmailMessage()
        msg.set_content(f"Hello {query.name},\n\nRegarding your ticket #{query.id}:\n> {query.message}\n\nOur Response:\n{reply_text}")
        msg['Subject'] = f"Re: Your Support Ticket #{query.id}"
        msg['From'] = system_email
        msg['To'] = query.email 
        
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(system_email, system_password)
                smtp.send_message(msg)
            flash("Reply sent to the user successfully!")
        except Exception as e:
            flash("Error sending email. Please try again.")
            print(e)
            
        return redirect(url_for('department_dashboard', dept_name=dept_name))
        
    return render_template('reply.html', query=query, department=dept_name.upper())


if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)