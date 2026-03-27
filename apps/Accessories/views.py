from django.shortcuts import render

from .models import Accessories 

def home(request):
    cat_name = request.GET.get('cat')
    if cat_name :
       all_productes = Accessories.objects.filter(Category__name=cat_name)   

    else:
       all_productes = Accessories.objects.all()
       
    return render(request, 'main/home.html', {'producte': all_productes})


# Create your views here.
