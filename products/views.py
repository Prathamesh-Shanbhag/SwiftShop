from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer


# --- Template Views (return HTML) ---

def product_list(request):
    products = Product.objects.filter(available=True)  # only show available products
    categories = Category.objects.all()
    category_slug = request.GET.get('category')        # reads ?category=shoes from URL

    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)  # filter by category

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)  # 404 if not found
    return render(request, 'products/product_detail.html', {'product': product})


# --- API ViewSets (return JSON) ---

class CategoryViewSet(viewsets.ModelViewSet):
    # ModelViewSet gives you list, create, retrieve, update, delete for free
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'   # use /api/products/categories/mens-shoes/ instead of ID

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']           # ?search=shoes
    ordering_fields = ['price', 'created_at', 'name'] # ?ordering=price
    lookup_field = 'slug'

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        # custom endpoint: /api/products/by_category/?slug=shoes
        category_slug = request.query_params.get('slug')
        if not category_slug:
            return Response({'error': 'category slug required'}, status=400)
        products = self.queryset.filter(category__slug=category_slug)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)