from django.contrib import admin
from .models import Ticket, TicketResponse


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'status', 'created_at')
    list_filter = ('status', "created_at")
    search_fields = ('subject', 'user__username')

@admin.register(TicketResponse)
class TicketResponseAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'user', 'message', 'created_at')
    search_fields = ('ticket__subject', 'user__username')       