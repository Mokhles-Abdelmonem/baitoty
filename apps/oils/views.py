from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Oil, Brand

def oil_list(request):
    brand_name = request.GET.get('brand')

    if brand_name:
        oils = Oil.objects.filter(brand__name__iexact=brand_name)
    else:
        oils = Oil.objects.all()

    brands = Brand.objects.all()

    return render(request, 'index.html', {
        'oils': oils,
        'brands': brands
    })
 

def oil_detail(request, id):
    oil = get_object_or_404(Oil, id=id)

    return render(request, 'oils/oil_detail.html', {
        'oil': oil
    })