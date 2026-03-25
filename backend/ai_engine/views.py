from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import get_dashboard_summary, get_ai_alerts_summary
import os
from tasks import enqueue_notification

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

@api_view(['GET'])
def dashboard_summary(request):
    return Response(get_dashboard_summary())


@api_view(['GET'])
def ai_decision_alerts(request):
    return Response(get_ai_alerts_summary())


@api_view(['POST'])
def send_alert_notification(request):
    """Send alert notification via SMS/Email/WhatsApp"""
    data = request.data
    alert = data.get('alert', {})
    notification_type = data.get('type', 'sms')
    recipient = data.get('recipient', '')

    if not recipient:
        return Response({"error": "Recipient is required"}, status=400)

    # Create notification message
    subject = f"AI Alert: {alert.get('title', 'Business Alert')}"
    body = f"""
AI Decision Alert:
{alert.get('message', '')}

Decision: {alert.get('decision', '')}
Recommended Action: {alert.get('recommended_action', '')}

Priority: {alert.get('priority', 'MEDIUM')}
"""

    # Send notification based on type
    if notification_type == 'email':
        email_recipient = os.getenv('EMAIL_RECIPIENT', recipient)
        enqueue_notification(subject, body, email=email_recipient)
    elif notification_type == 'whatsapp':
        whatsapp_recipient = os.getenv('WHATSAPP_RECIPIENT', recipient)
        enqueue_notification(subject, body, whatsapp=whatsapp_recipient)
    elif notification_type == 'sms':
        sms_recipient = os.getenv('SMS_RECIPIENT', recipient)
        enqueue_notification(subject, body, sms=sms_recipient)
    else:
        return Response({"error": "Invalid notification type"}, status=400)

    return Response({"message": f"Alert sent via {notification_type}"})


# ===== AUTHENTICATION =====
@api_view(['POST'])
def register_user(request):
    """Register a new user using phone (as username) and password"""
    phone = request.data.get('phone')
    email = request.data.get('email', '')
    password = request.data.get('password')

    if not phone or not password:
        return Response({"error": "Phone and password are required"}, status=400)

    if User.objects.filter(username=phone).exists():
        return Response({"error": "User already exists"}, status=400)

    user = User.objects.create_user(username=phone, email=email, password=password)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key})


@api_view(['POST'])
def login_user(request):
    """Authenticate user with phone/email and password"""
    identifier = (request.data.get('phone') or request.data.get('email') or request.data.get('identifier') or '').strip()
    password = request.data.get('password')

    if not identifier or not password:
        return Response({"error": "Phone/email and password are required"}, status=400)

    user = None
    # try authenticate directly (identifier as username)
    user = authenticate(username=identifier, password=password)
    if user is None and '@' in identifier:
        # attempt lookup by email (case-insensitive match)
        try:
            user_obj = User.objects.get(email__iexact=identifier)
            user = authenticate(username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

    if user is None:
        return Response({"error": "Invalid credentials"}, status=400)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key})
