import aiohttp
from config import WEATHER_API_KEY, DEFAULT_CITY

class WeatherAPI:
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

    @staticmethod
    async def get_weather(city_name: str = None) -> dict:
        if not city_name:
            city_name = DEFAULT_CITY

        params = {
            'q': city_name,
            'appid': WEATHER_API_KEY,
            'units': 'metric',
            'lang': 'ru'
        }

        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(WeatherAPI.BASE_URL, params=params) as response:
                    if response.status == 200:
                        return await response.json()
                    elif response.status == 404:
                        return {'error': 'Город не найден'}
                    else:
                        return {'error': f'Ошибка API: {response.status}'}
            except Exception as e:
                return {'error': f'Ошибка сети: {e}'}

    @staticmethod
    def parse_weather_data(data: dict) -> str:
        if 'error' in data:
            return f"❌ {data['error']}"

        city = data['name']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind']['speed']
        description = data['weather'][0]['description'].capitalize()

        msg = (
            f"🌆 Город: {city}\n"
            f"🌡 Температура: {temp:.1f}°C (ощущается как {feels_like:.1f}°C)\n"
            f"📝 Описание: {description}\n"
            f"💧 Влажность: {humidity}%\n"
            f"📊 Давление: {pressure} гПа\n"
            f"💨 Ветер: {wind_speed} м/с"
        )
        return msg