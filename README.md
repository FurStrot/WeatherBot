![Главное окно приложения](img/weather.jpg)
![python](https://img.shields.io/badge/Python-3.13+-blue.svg)
![TGBOT](https://img.shields.io/badge/Telegram-Bot-blue.svg)
# 🇺🇸 Weather Bot
A simple Telegram bot for tracking weather conditions in different cities with a simple request.
___
## What do you need to run it?
To run the program, you'll need Python version 3.13 and the modules listed in the `requirements.txt` file.

To automatically install the modules, use:
```
python -m pip install -r path/to/requirements.txt
```
After that create a `.env` file in the project root and add the environment variables.
```py
# Your bot token from @BotFather
BOT_TOKEN="your_bot_token"

# API key from the OpenWeatherMap website
WEATHER_API_KEY="your_api_key"
```
## About Bot
When using the bot, the user only needs to write the name of the city they're interested in. The city name can be
entered either using the `/weather` command or without it.

![пример](img/bot_work.png)
___
# 🇷🇺 Weather Bot
Простой телеграм бот для отслеживания погодных условий в разных городах по простому запросу.
___
## Что нужно для его запуска?
Для запуска программы вам понадобится Python, версии 3.13, и модули, перечисленные в файле `requirements.txt`.

Для автоматической установки модулей используйте:
```
python -m pip install -r path/to/requirements.txt
```
После этого создайте файл `.env` в корне проекта и добавьте переменные окружения
```py
# Токен вашего бота от @BotFather
BOT_TOKEN="ваш_токен_бота"

# API ключ с сайта OpenWeatherMap
WEATHER_API_KEY="ваш_api_ключ"
```
## О боте
При использовании бота пользователю достаточно написать название интересующего его города. Ввод названия города может 
осуществляться как с использованием команды `/weather`, так и без неё.

![пример](img/bot_work.png)
