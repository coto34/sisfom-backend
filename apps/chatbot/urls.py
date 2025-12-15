"""
URL routes for chatbot app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ChatbotViewSet

router = DefaultRouter()
router.register('', ChatbotViewSet, basename='chatbot')

urlpatterns = [
    path('', include(router.urls)),
]
