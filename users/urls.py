from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import UserViewSet, UserProfileViewSet, RegisterView, MeView


router = DefaultRouter()
router.register(r'users', UserViewSet, basename='users')
router.register(r'user-profiles', UserProfileViewSet, basename='user-profiles')


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('me/', MeView.as_view(), name='me'),
]