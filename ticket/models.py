from django.db import models
from django.contrib.auth.models import AbstractUser


# 1. User
class User(AbstractUser):
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('agent', 'Agent'),
        ('admin', 'Admin'),
    ]

    full_name = models.CharField(max_length=100)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return self.username


# 2. Ticket
class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    category = models.CharField(max_length=100)
    status = models.CharField(
        max_length=15, choices=STATUS_CHOICES, default='open'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='created_tickets'
    )

 


# 3. Ticket Assignment
class TicketAssignment(models.Model):
    ticket = models.ForeignKey(
        Ticket, on_delete=models.CASCADE, related_name='assignments'
    )
    assigned_to = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='assignments'
    )
    assigned_at = models.DateTimeField(auto_now_add=True)


# 4. Ticket Response
class TicketResponse(models.Model):
    ticket = models.ForeignKey(
        Ticket, on_delete=models.CASCADE, related_name='responses'
    )
    responder = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='responses'
    )
    response_message = models.TextField()
    responded_at = models.DateTimeField(auto_now_add=True)


# 5. SLA Policy
class SLAPolicy(models.Model):
    CATEGORY_CHOICES = [
        ('network_issue', 'Network Issue'),
        ('software_bug', 'Software Bug'),
        ('hardware_failure', 'Hardware Failure'),
        ('account_access', 'Account Access'),
        ('other', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    time_interval = models.IntegerField()  # hours
