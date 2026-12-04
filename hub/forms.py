from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, UserRole, UserProfile, Listing, MODULES, Enquiry, PriceObservation, Sale, Expense

class RegisterForm(UserCreationForm):
    email = forms.EmailField()
    phone = forms.CharField(required=False)
    preferred_language = forms.ChoiceField(choices=[("en","English"),("st","Sesotho")])
    role = forms.ChoiceField(choices=UserRole._meta.get_field("role").choices)
    class Meta:
        model = User
        fields = ("username","first_name","last_name","email","phone","preferred_language")

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ("module","area","title","category","description","price","currency","quantity","unit","contact_phone","image","expires_at")
        widgets = {"description": forms.Textarea(attrs={"rows":4})}

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ("message",)
        widgets = {"message": forms.Textarea(attrs={"rows":3})}

class PriceObservationForm(forms.ModelForm):
    class Meta:
        model = PriceObservation
        fields = ("product_name","shop_name","area","price","currency","unit","observed_at")

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ("reference","total","currency","notes")

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ("description","category","amount","currency","expense_date")
