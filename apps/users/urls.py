"""
URL routes for users app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MunicipalidadViewSet, RegisterView, LoginView, LogoutView,
    ProfileView, ChangePasswordView, CompleteOnboardingView, 
    FavoritoViewSet, HistorialLecturaViewSet
)

router = DefaultRouter()
router.register('municipalidades', MunicipalidadViewSet)
router.register('favoritos', FavoritoViewSet, basename='favoritos')
router.register('historial', HistorialLecturaViewSet, basename='historial')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/complete_onboarding/', CompleteOnboardingView.as_view(), name='complete-onboarding'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('', include(router.urls)),
]
