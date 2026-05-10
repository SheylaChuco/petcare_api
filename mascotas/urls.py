from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        MascotaListCreateView.as_view()
    ),

    path(
        '<int:pk>/',
        MascotaDetailView.as_view()
    ),
]