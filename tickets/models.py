from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    STATUS_CHOICES = (
        ('opent', 'باز'),
        ('in_progress', 'در حال بررسی'),
        ('closed', 'بسته شد'),
    )

    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    message = models.TextField(max_length=500)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} - {self.user.username}"
    

class TicketResponse(models.Model):
    ticket = models.ForeignKey('Ticket', on_delete=models.CASCADE, related_name="responses") 
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    message = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)    

    def __str__(self):
        return f"{self.ticket.id} ---{self.ticket.subject} --- {self.user.username}"