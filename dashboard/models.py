from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('citizen', 'Local Citizen'),
        ('police', 'Police Officer'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='citizen')
    police_id = models.CharField(max_length=50, blank=True, null=True)
    email_verified = models.BooleanField(default=False)
    phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

    def is_police(self):
        return self.role == 'police'

    def is_citizen(self):
        return self.role == 'citizen'


class CrimeReport(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('under_review', 'Under Review'),
        ('investigating', 'Investigating'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    CRIME_TYPES = [
        ('theft', 'Theft'),
        ('assault', 'Assault'),
        ('robbery', 'Robbery'),
        ('fraud', 'Fraud'),
        ('vandalism', 'Vandalism'),
        ('kidnapping', 'Kidnapping'),
        ('harassment', 'Harassment'),
        ('murder', 'Murder'),
        ('other', 'Other'),
    ]

    reporter = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='reports')
    crime_type = models.CharField(max_length=20, choices=CRIME_TYPES, default='other')
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    date_of_incident = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    assigned_officer = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_reports'
    )
    officer_notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reference_number = models.CharField(max_length=20, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.reference_number:
            import random, string
            self.reference_number = 'CRM' + ''.join(random.choices(string.digits, k=7))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference_number} - {self.title}"


class Incident(models.Model):
    """Legacy model to store incidents. Fields mirror CSV columns where possible."""
    date_reported = models.DateField(null=True, blank=True)
    city = models.CharField(max_length=128, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.city} - {self.date_reported}"


class Notification(models.Model):
    """Notification sent to a citizen when an officer updates their report status."""
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    report = models.ForeignKey(CrimeReport, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification for {self.recipient.username}: {self.message[:50]}"
