from django.urls import path
from .views import create_ticket, ticket_list, ticket_detail, reply_ticket

urlpatterns = [
    path('', ticket_list, name='ticket_list'),
    path('create/', create_ticket, name='create_ticket'),
    path('<int:ticket_id>/', ticket_detail, name='ticket_detail'),
    path("<int:ticket_id>/reply", reply_ticket, name="reply_ticket"),
]