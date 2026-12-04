import requests
from django.conf import settings

def send_whatsapp_message(to_number: str, message: str):
    """Send an opted-in WhatsApp text message using Meta Cloud API.
    Configure WHATSAPP_TOKEN and WHATSAPP_PHONE_NUMBER_ID in environment.
    Use approved templates for business-initiated messages outside the service window.
    """
    token = getattr(settings, "WHATSAPP_TOKEN", "")
    phone_id = getattr(settings, "WHATSAPP_PHONE_NUMBER_ID", "")
    if not token or not phone_id:
        raise RuntimeError("WhatsApp Cloud API credentials are not configured.")
    version = getattr(settings, "WHATSAPP_API_VERSION", "v22.0")
    url = f"https://graph.facebook.com/{version}/{phone_id}/messages"
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"messaging_product":"whatsapp","recipient_type":"individual",
              "to":to_number,"type":"text","text":{"body":message}},
        timeout=20,
    )
    response.raise_for_status()
    return response.json()
