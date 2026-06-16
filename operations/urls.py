from django.urls import path
from . import views

urlpatterns= [
    path('',views.homePage,name="home"),
    path('menu/',views.menu,name="menu"),
    path('about/',views.about,name="about"),
    path('reservations/',views.reservations,name="reserve"),
    path('home/',views.homePage,name="home")
]