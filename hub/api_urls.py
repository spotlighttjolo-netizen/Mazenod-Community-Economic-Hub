from rest_framework.routers import DefaultRouter
from .api import ListingViewSet, PriceViewSet, NotificationViewSet
router = DefaultRouter()
router.register("listings", ListingViewSet, basename="listing")
router.register("prices", PriceViewSet, basename="price")
router.register("notifications", NotificationViewSet, basename="notification")
urlpatterns = router.urls
