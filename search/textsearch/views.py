from django.shortcuts import render
from .models import Product
from django.db.models import Q
# Create your views here.
def search(request):
    products = Product.objects.all()
    brands = products.values_list('brand',flat=True).distinct()
    category = products.values_list('category', flat=True).distinct()
    search_val = request.GET.get('search','')
    brand_val = request.GET.get('brand','')
    category_val = request.GET.get('category','')
    if search_val:
        products = products.filter(
            Q(title__icontains=search_val)
        )
    context ={'products': products,
              'brands' : brands,
              'category' : category,
              'search_val': search_val,
              'brand_val': brand_val,
              'category_val': category_val,
          }
    return render(request, 'index.html', context)