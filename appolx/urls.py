from django.urls import path
from .views import *

urlpatterns = [
    path('',home),
    path('register/',register),
    path('login/',login),
    path('logout/',logout),
    path('addproduct/',addproduct),
    path('editfn/<int:eid>',editfn),
    path('deletepd/<int:did>',deletepd),
    path('detailspage/<int:deid>',detailspage),
    path('category/<int:cid>',categoryfn),
    path('search/',searchfn),
    path('userprofile/',userprofile),
    

]
