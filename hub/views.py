import json
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.http import JsonResponse, HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Listing, UserRole, Notification, Application, Enquiry, PriceObservation, Sale, Expense, MODULES, AuditLog
from .forms import RegisterForm, ListingForm, EnquiryForm, PriceObservationForm, SaleForm, ExpenseForm

MODULE_SLUGS = {key for key, label in MODULES}

def home(request):
    listings = Listing.objects.filter(status="published")[:8]
    counts = {key: Listing.objects.filter(module=key, status="published").count() for key, _ in MODULES}
    return render(request, "hub/home.html", {"listings": listings, "modules": MODULES, "counts": counts})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserRole.objects.create(user=user, role=form.cleaned_data["role"])
            login(request, user)
            messages.success(request, "Welcome to Mazenod Community Economic Hub.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "hub/form_page.html", {"form": form, "heading": "Create your free account"})

def module_list(request, module):
    if module not in MODULE_SLUGS:
        return redirect("home")
    qs = Listing.objects.filter(module=module, status="published").select_related("owner","area")
    q = request.GET.get("q","").strip()
    if q:
        qs = qs.filter(title__icontains=q) | qs.filter(description__icontains=q)
    return render(request, "hub/listings.html", {"listings": qs, "module": dict(MODULES).get(module), "module_key": module})

def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk, status="published")
    form = EnquiryForm(request.POST or None)
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.listing = listing
            enquiry.sender = request.user
            enquiry.save()
            Notification.objects.create(user=listing.owner, title="New enquiry", message=f"{request.user} sent an enquiry about {listing.title}.")
            messages.success(request, "Your enquiry has been sent.")
            return redirect("listing_detail", pk=pk)
    return render(request, "hub/listing_detail.html", {"listing": listing, "form": form})

@login_required
def dashboard(request):
    roles = request.user.hub_roles.values_list("role", flat=True)
    context = {
        "roles": roles,
        "my_listings": Listing.objects.filter(owner=request.user).count(),
        "pending_listings": Listing.objects.filter(status="pending").count() if request.user.is_staff else None,
        "applications": Application.objects.filter(applicant=request.user).count(),
        "enquiries": Enquiry.objects.filter(sender=request.user).count(),
        "notifications": Notification.objects.filter(user=request.user)[:6],
        "modules": MODULES,
    }
    return render(request, "hub/dashboard.html", context)

@login_required
def create_listing(request):
    form = ListingForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.owner = request.user
        obj.contact_phone = obj.contact_phone or request.user.phone or ""
        obj.status = "published" if request.user.is_staff else "pending"
        obj.save()
        AuditLog.objects.create(actor=request.user, action="listing_created", object_type="Listing", object_id=str(obj.pk))
        messages.success(request, "Listing submitted for review.")
        return redirect("dashboard")
    return render(request, "hub/form_page.html", {"form": form, "heading": "Create an economic listing"})

@login_required
def my_listings(request):
    return render(request, "hub/my_listings.html", {"listings": Listing.objects.filter(owner=request.user)})

@login_required
def apply_job(request, pk):
    job = get_object_or_404(Listing, pk=pk, module="employment", status="published")
    if request.method == "POST":
        cover = request.POST.get("cover_letter","")
        Application.objects.get_or_create(job=job, applicant=request.user, defaults={"cover_letter":cover})
        Notification.objects.create(user=job.owner, title="New job application", message=f"{request.user} applied for {job.title}.")
        messages.success(request, "Your application has been recorded.")
    return redirect("listing_detail", pk=pk)

@login_required
def price_list(request):
    prices = PriceObservation.objects.filter(verified=True).select_related("area")
    return render(request, "hub/prices.html", {"prices": prices})

@login_required
def submit_price(request):
    form = PriceObservationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.submitted_by = request.user
        item.save()
        messages.success(request, "Price submitted for verification.")
        return redirect("prices")
    return render(request, "hub/form_page.html", {"form":form,"heading":"Submit a food price"})

@login_required
def kasi_biz(request):
    sales = Sale.objects.filter(trader=request.user)
    expenses = Expense.objects.filter(trader=request.user)
    total_sales = sales.aggregate(v=Sum("total"))["v"] or 0
    total_expenses = expenses.aggregate(v=Sum("amount"))["v"] or 0
    return render(request, "hub/kasi_biz.html", {"sales":sales[:10],"expenses":expenses[:10],"total_sales":total_sales,"total_expenses":total_expenses,"profit":total_sales-total_expenses})

@login_required
def add_sale(request):
    form = SaleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        sale = form.save(commit=False); sale.trader = request.user; sale.save()
        return redirect("kasi_biz")
    return render(request,"hub/form_page.html",{"form":form,"heading":"Record a sale"})

@login_required
def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        expense = form.save(commit=False); expense.trader = request.user; expense.save()
        return redirect("kasi_biz")
    return render(request,"hub/form_page.html",{"form":form,"heading":"Record a business expense"})

@login_required
def notifications(request):
    items = Notification.objects.filter(user=request.user)
    items.filter(read_at__isnull=False)
    return render(request,"hub/notifications.html",{"notifications":items})

@login_required
def admin_overview(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Administrator access required.")
    stats = {
        "users": __import__("django.contrib.auth", fromlist=["get_user_model"]).get_user_model().objects.count(),
        "listings": Listing.objects.count(),
        "pending": Listing.objects.filter(status="pending").count(),
        "published": Listing.objects.filter(status="published").count(),
    }
    return render(request,"hub/admin_overview.html",{"stats":stats,"pending_listings":Listing.objects.filter(status="pending")[:20]})

@login_required
def review_listing(request, pk, action):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    if not request.user.is_staff:
        return HttpResponseForbidden()
    item = get_object_or_404(Listing, pk=pk)
    if action in ("approve","reject"):
        item.status = "published" if action == "approve" else "rejected"
        item.save(update_fields=["status","updated_at"])
        AuditLog.objects.create(actor=request.user,action=f"listing_{action}",object_type="Listing",object_id=str(item.pk))
        messages.success(request, f"Listing {action}d.")
    return redirect("admin_overview")
