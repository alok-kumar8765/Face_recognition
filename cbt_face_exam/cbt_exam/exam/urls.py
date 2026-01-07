from django.urls import path
from .views import exam_login, verify_face

urlpatterns = [
    path('', exam_login, name='exam_login'),      # GET page
    path('verify/', verify_face, name='verify_face'),  # POST API
]
