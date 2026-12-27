from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryAPIView.as_view()),
    path('categories/<int:pk>/', CategoryAPIView.as_view()),

    path('suppliers/', SupplierAPIView.as_view()),
    path('suppliers/<int:pk>/', SupplierAPIView.as_view()),

    path('products/', ProductAPIView.as_view()),
    path('products/<int:pk>/', ProductAPIView.as_view())

]
