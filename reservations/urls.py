from django.urls import path
from reservations.views import reservations_list

urlpatterns = [
    path('list', reservations_list)
]
