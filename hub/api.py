from rest_framework import serializers, viewsets, permissions
from .models import Listing, PriceObservation, Notification

class ListingSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.get_full_name", read_only=True)
    class Meta:
        model = Listing
        fields = ["id","module","title","category","description","price","currency","quantity","unit","area","owner_name","created_at"]

class ListingViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ListingSerializer
    permission_classes = [permissions.AllowAny]
    search_fields = ["title","description","category"]
    filterset_fields = ["module","area"]
    ordering_fields = ["created_at","price"]
    def get_queryset(self):
        return Listing.objects.filter(status="published").select_related("owner","area")

class PriceSerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceObservation
        fields = ["id","product_name","shop_name","area","price","currency","unit","observed_at"]

class PriceViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PriceSerializer
    permission_classes = [permissions.AllowAny]
    queryset = PriceObservation.objects.filter(verified=True).select_related("area")

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ["id","title","message","read_at","created_at"]

class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)
