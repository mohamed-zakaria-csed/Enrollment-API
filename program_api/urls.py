from django.urls import path, include
from rest_framework import routers
from .views import ProgramViewSet

router = routers.DefaultRouter()
router.register(r'programs', ProgramViewSet) 

urlpatterns = [
    path('', include(router.urls)),
]