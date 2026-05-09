import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType
from config import TOKEN
from extensions import APIException, CurrencyConverter

# Инициализация VK
vk = vk_api.VkApi(token=TOKEN)
longpoll = VkLongPoll(vk)

# Список для команды /values
available_currencies = ["евро", "доллар", "рубль"]


def send_message(user_id, text):
    vk.method("messages.send", {
        "user_id": user_id,
        "message": text,
        "random_id": 0
    })


print("Бот запущен и готов к работе...")

for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me:
        text = event.text.lower()
        user_id = event.user_id

        try:
            # Команды /start и /help
            # Команды /start и /help
            if text in ["/start", "/help"]:
                help_text = (
                    "Инструкция:\n"
                    "Введите запрос в формате:\n"
                    "<валюта> <в какую валюту> <количество>\n"
                    "Пример: евро доллар 100\n\n"
                    "Команды:\n"
                    "/values - список доступных валют"
                    "/help - помощь"
                )
                send_message(user_id, help_text)
            # Команда /values
            elif text == "/values":
                val_text = "Доступные валюты: " + ", ".join(available_currencies)
                send_message(user_id, val_text)

            # Обработка конвертации
            else:
                parts = text.split()

                if len(parts) != 3:
                    raise APIException("Неверное количество параметров. Пример: евро доллар 500")

                base, quote, amount = parts
                result = CurrencyConverter.get_price(base, quote, amount)

                # Форматируем вывод: 2 знака после запятой
                send_message(user_id, f"Результат: {amount} {base} = {result:.2f} {quote}")

        except APIException as e:
            # Перехватываем наши ошибки (неверная валюта, одинаковые валюты и т.д.)
            send_message(user_id, f"Ошибка пользователя:\n{e}")
        except Exception as e:
            # Перехватываем любые другие системные ошибки, чтобы бот не упал
            send_message(user_id, f"Системная ошибка:\n{e}")