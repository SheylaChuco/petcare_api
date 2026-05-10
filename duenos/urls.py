from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        DuenoListCreateView.as_view()
    ),

    path(
        '<int:pk>/',
        DuenoDetailView.as_view()
    ),
]