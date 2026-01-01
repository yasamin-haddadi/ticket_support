from django.shortcuts import render, redirect
from .forms import TicketForm, TicketResponse
from .models import Ticket
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.contrib import messages
from django.shortcuts import get_object_or_404

@login_required
def create_ticket(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            return redirect("ticket_list")
    else:
        form = TicketForm()
    return render(request, "tickets/create_ticket.html", {"form": form})


@login_required
def ticket_list(request):
    if request.user.is_staff:
        tickets = Ticket.objects.all().order_by("-created_at")
    else:
        tickets = Ticket.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "tickets/list_tickets.html", {"tickets": tickets})


@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    if request.user != ticket.user and not request.user.is_staff:
        raise Http404("شما دسترسی لازم برای این بخش را ندارید.")
    return render(request, "tickets/detail_ticket.html", {"ticket": ticket})
    

def reply_ticket(request, ticket_id):
    ticket = Ticket.objects.get(id=ticket_id, user=request.user)
    if request.user != ticket.user and not request.user.is_staff:
        raise Http404("شما دسترسی لازم برای این بخش را ندارید.")

    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            response = form.save(commit=False)
            response.ticket = ticket
            response.user = request.user
            response.save()

            if request.user.is_staff:
                ticket.status = "in_progress"
            else:
                ticket.status = "open"

            ticket.save()

            messages.success(request, "پاسخ شما ثبت شد")

            return redirect("ticket_detail", ticket_id=ticket_id)
    else:
        form = TicketResponse()

    return render(request, "tickets/reply_ticket.html", {"ticket": ticket, "form": form} )