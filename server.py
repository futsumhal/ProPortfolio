from flask import Flask,render_template,request,redirect,flash
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
load_dotenv()

import os

EMAIL_USER = os.environ.get("EMAIL_USER")
EMAIL_PASS = os.environ.get("EMAIL_PASS")


app= Flask(__name__)

@app.route('/')
def portofolioo():
    return render_template("index.html")

@app.route('/send-message', methods=['POST'])
def send_message():
    name = request.form.get('name')
    email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')

    full_message = f"""
    New message from your portfolio:

    Name: {name}
    Email: {email}
    Subject: {subject}

    Message:
    {message}
    """

    msg = MIMEText(full_message)
    msg['Subject'] = f"Portfolio Contact: {subject}"
    msg['From'] = "futsumhal@gmail.com"
    msg['To'] = "futsumhal@gmail.com"


    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
        server.quit()
        return "success"
    except Exception as e:
        return "error"

if __name__ == "__main__":
    app.run(debug=True)