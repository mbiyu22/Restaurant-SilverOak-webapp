from django.shortcuts import render,redirect
from .models import silverMenu
from .forms import reserveView
# Create your views here.

def homePage(request):
    return render(request ,'home.html')

def menu(request):
    menu_data=silverMenu.objects.all()
    return render(request, 'menu.html', {'menu': menu_data})

def about(request):
    return render(request , 'about.html')

def reservations(request):
    form=reserveView()
    if request.method == 'POST':
        form= reserveView(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reserve')
            
    else:
        form=reserveView()
    return render(request , 'reserve.html',{'form':form})