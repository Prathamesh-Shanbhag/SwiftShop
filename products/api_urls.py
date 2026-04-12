# products/api_urls.py  — API routes (DRF router auto-generates all CRUD URLs)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('categories', views.CategoryViewSet, basename='category')
router.register('', views.ProductViewSet, basename='product')

urlpatterns = [path('', include(router.urls))]