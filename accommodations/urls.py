from django.urls import path
from accommodations.views import accommodation_list

urlpatterns = [
    path('list', accommodation_list)
]
