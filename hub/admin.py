from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserRole, CommunityArea, UserProfile, Listing, Application, Enquiry, Notification, PriceObservation, Sale, Expense, AuditLog

@admin.register(User)
class HubUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Community details", {"fields": ("phone","preferred_language","is_verified")}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Community details", {"fields": ("email","phone","preferred_language")}),)

for model in [UserRole, CommunityArea, UserProfile, Listing, Application, Enquiry,
              Notification, PriceObservation, Sale, Expense, AuditLog]:
    admin.site.register(model)
