import requests
import json


class APIException(Exception):
    """Класс для создания собственных ошибок бота"""
    pass


class CurrencyConverter:
    @staticmethod
    def get_price(base, quote, amount):
        base = base.lower()
        quote = quote.lower()

        # Словарь соответствия русских названий и кодов API
        currencies = {
            "евро": "EUR",
            "доллар": "USD",
            "рубль": "RUB"
        }

        # 1. Проверка: не одинаковые ли валюты?
        if base == quote:
            raise APIException("Нельзя переводить одинаковые валюты.")

        # 2. Проверка: существует ли базовая валюта в нашем списке?
        if base not in currencies:
            raise APIException(f"Не удалось обработать валюту '{base}'.")

        # 3. Прокачка: проверка существует ли целевая валюта?
        if quote not in currencies:
            raise APIException(f"Не удалось обработать валюту '{quote}'.")

        # 4. Проверка: является ли количество числом (поддержка дробных 0.5)
        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f"Не удалось обработать количество '{amount}'. Введите число.")

        # Получение данных из API
        base_ticker = currencies[base]
        quote_ticker = currencies[quote]

        url = f"https://api.exchangerate-api.com/v4/latest/{base_ticker}"

        try:
            response = requests.get(url)
            response.raise_for_status()  # Проверка, что запрос прошел успешно
            data = json.loads(response.text)

            rate = data["rates"][quote_ticker]
            total = rate * amount
            return total

        except Exception as e:
            # Если API недоступно или произошла сетевая ошибка
            raise APIException(f"Ошибка при запросе к API: {e}")