from django.shortcuts import render, redirect
import requests
from .models import City
from .forms import CityForm

def delete_city_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == "POST":
        city_id = request.POST.get('id')
        city = City.objects.filter(id=city_id).first()
        if city:
            city.delete()
    return redirect('city_list')

def add_city_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "POST":
        form = CityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("city_list")
    else:
        form = CityForm()
    context = {'form': form}
    return render(request, "add_city.html", context)


def city_list_view(request):
    cities = City.objects.all()
    context = {'cities': cities}
    return render(request, 'city_list.html', context)


def show_temp_view(request):
    city_id = request.GET.get('id')
    if city_id:
        city = City.objects.filter(id=city_id).first()
    else:
        city = City.objects.first()
#برای زدن آیدی دستی
    if not city:
        return render(request, 'show_temp.html')        


    lat, lon = city.lat, city.lon
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}¤t_weather=true"
    try:
        data = requests.get(url).json()
        temp = data['current_weather']['temperature']
    except Exception:
        temp = None
        
    context = {
    'city': city.title, 
    'temp': temp,
    }
    return render(request, 'show_temp.html', context)

