from django.urls import path
from .views import register_candidate, register_success

urlpatterns = [
    path('register/', register_candidate, name='register'),
    path('register/success/', register_success, name='register_success'),

]
