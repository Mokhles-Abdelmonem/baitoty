from django.urls import path
from .views import oil_list , oil_detail
 

urlpatterns = [
    path('', oil_list, name='oil_list'),  
    path('oil_list/', oil_list),
    path('oil/<int:id>/', oil_detail, name='oil_detail'),
]