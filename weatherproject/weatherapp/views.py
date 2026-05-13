from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):

    if request.method == "POST":
        city = request.POST['city']
    else:
        city = 'indore'

    # OpenWeather API
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=95c9c6eab7ea5475d073649ff78be209"

    PARAMS = {'units': 'metric'}

    # Google Image API
    API_KEY = 'YOUR_GOOGLE_API_KEY'
    SEARCH_ENGINE_ID = 'YOUR_SEARCH_ENGINE_ID'

    query = city + " 1920x1080"

    page = 1
    start = (page - 1) * 10 + 1

    searchType = 'image'

    city_url = (
        f"https://www.googleapis.com/customsearch/v1?"
        f"key={API_KEY}&cx={SEARCH_ENGINE_ID}"
        f"&q={query}&searchType={searchType}&start={start}"
    )

    try:

        # Weather data
        data = requests.get(url, params=PARAMS).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        day = datetime.date.today()

        # Image data
        image_data = requests.get(city_url).json()

        search_items = image_data.get("items")

        image_url = search_items[0]['link']

        context = {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occured': False,
            'image_url': image_url,
        }

        return render(request, 'weather/index.html', context)

    except Exception as e:

        messages.error(request, 'Entered city is not available to API')

        day = datetime.date.today()

        context = {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': city,
            'exception_occured': True,
            'image_url': '',
        }

        return render(request, 'weather/index.html', context)