from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryAPIView.as_view()),
    path('categories/<int:pk>/', CategoryAPIView.as_view()),

    path('suppliers/', SupplierAPIView.as_view()),
    path('suppliers/<int:pk>/', SupplierAPIView.as_view()),

    path('products/', ProductAPIView.as_view()),
    path('products/<int:pk>/', ProductAPIView.as_view()),
    
    path("warehouses/", WarehouseCreateShowAPIView.as_view(), name='create show warehouses'),
    path("warehouses/<int:pk>/", WarehouseUpdateDeleteAPIView.as_view(), name="update and delete warehouses"),
    
    path("stock/", StockShowAPIVew.as_view(), name="Show stocks"),
    path("stock/<int:pk>/", StockShowbyIDAPIVew.as_view(), name="Show stocks by ID"),
    
    path("stock_in/", StockInCreateListAPIView.as_view(), name="create and show stockin"),
    path("stock_out/", StockOutCreateShowAPIView.as_view(), name="create and show stock out")
]
