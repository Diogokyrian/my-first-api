from django.urls import path, include
from rest_framework import routers
from products.views import HospitalViewSet

router = routers.DefaultRouter()
router.register(r'hospitals', HospitalViewSet, basename='hospital')

urlpatterns = [
    path('', include(router.urls)),
]
