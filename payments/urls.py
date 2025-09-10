from django.urls import path
from payments.views import payments_list

urlpatterns = [
    path('list', payments_list)
]
