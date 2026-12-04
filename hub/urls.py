from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="hub/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/listings/new/", views.create_listing, name="create_listing"),
    path("dashboard/listings/", views.my_listings, name="my_listings"),
    path("dashboard/notifications/", views.notifications, name="notifications"),
    path("dashboard/kasi-biz/", views.kasi_biz, name="kasi_biz"),
    path("dashboard/kasi-biz/sale/", views.add_sale, name="add_sale"),
    path("dashboard/kasi-biz/expense/", views.add_expense, name="add_expense"),
    path("dashboard/admin/", views.admin_overview, name="admin_overview"),
    path("dashboard/admin/listings/<uuid:pk>/<str:action>/", views.review_listing, name="review_listing"),
    path("food-prices/", views.price_list, name="prices"),
    path("food-prices/submit/", views.submit_price, name="submit_price"),
    path("listing/<uuid:pk>/", views.listing_detail, name="listing_detail"),
    path("listing/<uuid:pk>/apply/", views.apply_job, name="apply_job"),
    path("<str:module>/", views.module_list, name="module_list"),
]
