from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated, IsAdminUser

# Create your views here.


class CategoryAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        if pk:
            category = Category.objects.get(id=pk)
            serializer = CategorySerializer(category)
            return Response(serializer.data)
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)


    def post(self, request):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can create categories'}, status=status.HTTP_403_FORBIDDEN)
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can update categories'}, status=status.HTTP_403_FORBIDDEN)
        category = Category.objects.get(id=pk)
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can delete categories'}, status=status.HTTP_403_FORBIDDEN)
        category = Category.objects.get(id=pk)
        category.delete()
        return Response({'message': 'Category deleted successfully'})


    
    
    
    

class SupplierAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        if pk:
            supplier = Supplier.objects.get(id=pk)
            serializer = SupplierSerializer(supplier)
            return Response(serializer.data)
        suppliers = Supplier.objects.all()
        serializer = SupplierSerializer(suppliers, many=True)
        return Response(serializer.data)


    def post(self, request):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can create suppliers'}, status=status.HTTP_403_FORBIDDEN)
        serializer = SupplierSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can update suppliers'}, status=status.HTTP_403_FORBIDDEN)
        supplier = Supplier.objects.get(id=pk)
        serializer = SupplierSerializer(supplier, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can delete suppliers'}, status=status.HTTP_403_FORBIDDEN)
        supplier = Supplier.objects.get(id=pk)
        supplier.delete()
        return Response({'message': 'Supplier deleted successfully'})

    
    
    
    
class ProductAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        if pk:
            product = Product.objects.get(id=pk)
            serializer = ProductSerializer(product)
            return Response(serializer.data)
        products = Product.objects.all()
        name = request.query_params.get('name')
        category = request.query_params.get('category')
        if name:
            products = products.filter(name__icontains=name)
        if category:
            products = products.filter(category_id=category)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


    def post(self, request):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can create products'}, status=status.HTTP_403_FORBIDDEN)
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can update products'}, status=status.HTTP_403_FORBIDDEN)
        product = Product.objects.get(id=pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):
        if not request.user.is_staff:
            return Response({'error': 'Only admin can delete products'}, status=status.HTTP_403_FORBIDDEN)
        product = Product.objects.get(id=pk)
        product.delete()
        return Response({'message': 'Product deleted successfully'})