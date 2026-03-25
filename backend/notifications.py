import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from twilio.rest import Client

# Environment variables expected:
# EMAIL_HOST, EMAIL_PORT, EMAIL_HOST_USER, EMAIL_HOST_PASSWORD
# TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_FROM


def send_email(subject: str, body: str, to_email: str):
    host = os.getenv('EMAIL_HOST')
    port = int(os.getenv('EMAIL_PORT', '587'))
    user = os.getenv('EMAIL_HOST_USER')
    password = os.getenv('EMAIL_HOST_PASSWORD')

    if not all([host, port, user, password]):
        print('Email configuration incomplete; skipping email send')
        return

    msg = MIMEMultipart()
    msg['From'] = user
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(host, port)
        server.starttls()
        server.login(user, password)
        server.send_message(msg)
        server.quit()
        print(f"Sent email to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")


def send_whatsapp_message(body: str, to_number: str):
    sid = os.getenv('TWILIO_ACCOUNT_SID')
    token = os.getenv('TWILIO_AUTH_TOKEN')
    from_number = os.getenv('TWILIO_WHATSAPP_FROM')

    if not all([sid, token, from_number]):
        print('Twilio configuration incomplete; skipping whatsapp')
        return

    client = Client(sid, token)
    try:
        msg = client.messages.create(
            body=body,
            from_=f'whatsapp:{from_number}',
            to=f'whatsapp:{to_number}'
        )
        print(f"Sent whatsapp message to {to_number}: {msg.sid}")
    except Exception as e:
        print(f"Failed to send whatsapp message: {e}")


def send_sms_message(body: str, to_number: str):
    """Send SMS message using Twilio"""
    sid = os.getenv('TWILIO_ACCOUNT_SID')
    token = os.getenv('TWILIO_AUTH_TOKEN')
    from_number = os.getenv('TWILIO_SMS_FROM')

    if not all([sid, token, from_number]):
        print('Twilio SMS configuration incomplete; skipping SMS')
        return

    client = Client(sid, token)
    try:
        msg = client.messages.create(
            body=body,
            from_=from_number,
            to=to_number
        )
        print(f"Sent SMS to {to_number}: {msg.sid}")
    except Exception as e:
        print(f"Failed to send SMS: {e}")
