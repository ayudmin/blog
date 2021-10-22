from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product


@login_required
def ShopHomePage(request):
    shop_product = Product.objects.all()
    context = {
        'shop_product_list': shop_product
    }
    return render(request, 'Eirmon_shop/home.html', context)


