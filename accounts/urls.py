from django.urls import path,include
from .views import *
urlpatterns = [
    path('', dashboard, name="dashboard"),
    path('login', login_view, name='login'),
]