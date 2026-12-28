from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('suppliers', SupplierListViewSet, basename='supplier')
router.register('admin/suppliers', SupplierAdminViewSet, basename='admin-supplier')


urlpatterns = [
    path('', include(router.urls)),

    path('categories/', CategoryListAPIView.as_view()),
    path('categories/create/', CategoryCreateAPIView.as_view()),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view()),

    path('products/', ProductListAPIView.as_view()),
    path('products/create/', ProductCreateAPIView.as_view()),
    path('products/<int:pk>/', ProductDetailAPIView.as_view()),
    path('products/<int:pk>/edit/', ProductUpdateDeleteAPIView.as_view()),

    path("warehouses/", WarehouseCreateShowAPIView.as_view(), name='create show warehouses'),
    path("warehouses/<int:pk>/", WarehouseUpdateDeleteAPIView.as_view(), name="update and delete warehouses"),
    
    path("stock/", StockShowAPIVew.as_view(), name="Show stocks"),
    path("stock/<int:pk>/", StockShowbyIDAPIVew.as_view(), name="Show stocks by ID"),
    
    path("stock_in/", StockInCreateListAPIView.as_view(), name="create and show stockin"),
    path("stock_out/", StockOutCreateShowAPIView.as_view(), name="create and show stock out"),

]