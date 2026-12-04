import hmac, hashlib
from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])
@csrf_exempt
def webhook(request):
    if request.method == "GET":
        mode = request.GET.get("hub.mode")
        token = request.GET.get("hub.verify_token")
        challenge = request.GET.get("hub.challenge")
        if mode == "subscribe" and token == settings.WHATSAPP_VERIFY_TOKEN:
            return HttpResponse(challenge or "")
        return HttpResponseForbidden("Verification failed")

    secret = settings.WHATSAPP_APP_SECRET
    signature = request.headers.get("X-Hub-Signature-256", "")
    if secret:
        digest = hmac.new(secret.encode(), request.body, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(signature, "sha256=" + digest):
            return HttpResponseForbidden("Invalid signature")
    # Production extension: persist webhook events and process asynchronously.
    return HttpResponse("EVENT_RECEIVED")

from django.urls import path
urlpatterns = [path("", webhook, name="whatsapp_webhook")]
