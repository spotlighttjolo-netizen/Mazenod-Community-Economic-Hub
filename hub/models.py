import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

MODULES = [
    ("employment", "JobConnect – Employment"),
    ("agriculture", "AgriConnect – Agriculture"),
    ("business", "BizConnect – Local Businesses"),
    ("food_prices", "FoodPrice – Food Prices"),
    ("training", "SkillUp – Training"),
    ("transport", "MoveSmart – Transport"),
    ("kasi_biz", "KasiBiz – Informal Business"),
    ("recycling", "EcoCash – Recycling"),
    ("services", "HandyConnect – Home Services"),
    ("intelligence", "Economic Intelligence"),
]
ROLE_CHOICES = [
    ("community_admin", "Community Administrator"),
    ("employment_officer", "Employment Officer"),
    ("employer", "Employer"),
    ("job_seeker", "Job Seeker"),
    ("farmer", "Farmer"),
    ("buyer", "Buyer"),
    ("business_owner", "Business Owner"),
    ("customer", "Customer"),
    ("training_provider", "Training Provider"),
    ("student", "Student / Trainee"),
    ("transport_operator", "Transport Operator"),
    ("informal_trader", "Informal Trader"),
    ("waste_collector", "Waste Collector"),
    ("service_provider", "Service Provider"),
    ("community_member", "Community Member"),
]

class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=25, unique=True, blank=True, null=True)
    preferred_language = models.CharField(max_length=2, choices=[("en","English"),("st","Sesotho")], default="en")
    is_verified = models.BooleanField(default=False)
    def __str__(self):
        return self.get_full_name() or self.username

class UserRole(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hub_roles")
    role = models.CharField(max_length=40, choices=ROLE_CHOICES)
    assigned_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user","role"], name="unique_user_hub_role")]

class CommunityArea(models.Model):
    name = models.CharField(max_length=150, unique=True)
    district = models.CharField(max_length=100, default="Maseru")
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    area = models.ForeignKey(CommunityArea, on_delete=models.SET_NULL, null=True, blank=True)
    village = models.CharField(max_length=150, blank=True)
    bio = models.TextField(blank=True)
    whatsapp_opt_in = models.BooleanField(default=False)
    def __str__(self): return f"Profile: {self.user}"

class Listing(models.Model):
    STATUS = [("pending","Pending review"),("published","Published"),("rejected","Rejected"),("closed","Closed")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    module = models.CharField(max_length=30, choices=MODULES, db_index=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="listings")
    area = models.ForeignKey(CommunityArea, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=220)
    category = models.CharField(max_length=120, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=3, default="LSL")
    quantity = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    unit = models.CharField(max_length=40, blank=True)
    contact_phone = models.CharField(max_length=25, blank=True)
    image = models.ImageField(upload_to="listings/%Y/%m/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS, default="pending", db_index=True)
    source_url = models.URLField(blank=True)
    expires_at = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["module","status","created_at"]), models.Index(fields=["area","module"])]
    def __str__(self): return self.title

class Application(models.Model):
    STATUS = [("submitted","Submitted"),("reviewing","Reviewing"),("shortlisted","Shortlisted"),("accepted","Accepted"),("rejected","Rejected"),("withdrawn","Withdrawn")]
    job = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="applications", limit_choices_to={"module":"employment"})
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="job_applications")
    cover_letter = models.TextField(blank=True)
    cv = models.FileField(upload_to="applications/cvs/", blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="submitted")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["job","applicant"], name="unique_job_applicant")]

class Enquiry(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="enquiries")
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sent_enquiries")
    message = models.TextField()
    status = models.CharField(max_length=20, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    title = models.CharField(max_length=180)
    message = models.TextField()
    read_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created_at"]

class PriceObservation(models.Model):
    product_name = models.CharField(max_length=180)
    shop_name = models.CharField(max_length=180)
    area = models.ForeignKey(CommunityArea, on_delete=models.SET_NULL, null=True, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=3, default="LSL")
    unit = models.CharField(max_length=60, blank=True)
    observed_at = models.DateField()
    verified = models.BooleanField(default=False)
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    class Meta: ordering = ["-observed_at"]

class Sale(models.Model):
    trader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hub_sales")
    reference = models.CharField(max_length=40, unique=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=3, default="LSL")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Expense(models.Model):
    trader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hub_expenses")
    description = models.CharField(max_length=220)
    category = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=3, default="LSL")
    expense_date = models.DateField()

class AuditLog(models.Model):
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=100)
    object_type = models.CharField(max_length=100, blank=True)
    object_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    details = models.JSONField(default=dict, blank=True)
