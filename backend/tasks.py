import threading
from notifications import send_email, send_whatsapp_message, send_sms_message


def notify_async(subject, body, email=None, whatsapp=None, sms=None):
    """Send notifications asynchronously using threading"""
    def _send_notifications():
        try:
            if email:
                send_email(subject, body, email)
            if whatsapp:
                send_whatsapp_message(body, whatsapp)
            if sms:
                send_sms_message(body, sms)
        except Exception as e:
            print(f"Notification failed: {e}")

    # Start notification in background thread
    thread = threading.Thread(target=_send_notifications, daemon=True)
    thread.start()


def enqueue_notification(subject, body, email=None, whatsapp=None, sms=None):
    """Enqueue notification for async processing"""
    notify_async(subject, body, email=email, whatsapp=whatsapp, sms=sms)
