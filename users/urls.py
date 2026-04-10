from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.role_dashboard, name="role_dashboard"),
    path("ai-assistant/", views.ai_assistant, name="ai_assistant"),
]
