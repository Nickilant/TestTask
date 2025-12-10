"""
Скрипт для отправки текста из файла в Telegram-чат
"""

import requests
import sys
import os

BOT_TOKEN = "8291880431:AAHgClmnN6iJ2bNMncsipoNxCg-tr13ju-Y"  # Получить у @BotFather
CHAT_ID = "-5016010231"  # ID чата (можно узнать у @userinfobot)



def send_telegram_message(text: str, bot_token: str, chat_id: str) -> bool:
    """
    Отправка сообщения в Telegram

    Args:
        text: текст сообщения
        bot_token: токен бота
        chat_id: ID чата

    Returns:
        True если успешно, False если ошибка
    """
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()

        result = response.json()

        if result.get('ok'):
            print(" Сообщение успешно отправлено!")
            return True
        else:
            print(f" Ошибка API: {result.get('description', 'Неизвестная ошибка')}")
            return False

    except requests.exceptions.RequestException as e:
        print(f" Ошибка соединения: {e}")
        return False
    except Exception as e:
        print(f" Неожиданная ошибка: {e}")
        return False


def read_file(filepath: str) -> str:
    """Чтение текста из файла"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f" Файл не найден: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f" Ошибка чтения файла: {e}")
        sys.exit(1)


def split_message(text: str, max_length: int = 4096) -> list:
    """
    Разделение длинного текста на части (лимит Telegram - 4096 символов)
    """
    if len(text) <= max_length:
        return [text]

    parts = []
    while text:
        if len(text) <= max_length:
            parts.append(text)
            break

        split_pos = text.rfind('\n', 0, max_length)
        if split_pos == -1:
            split_pos = max_length

        parts.append(text[:split_pos])
        text = text[split_pos:].lstrip()

    return parts


def main():
    """Основная функция"""
    # Проверка настроек
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE" or CHAT_ID == "YOUR_CHAT_ID_HERE":
        print(" Ошибка: необходимо заполнить BOT_TOKEN и CHAT_ID в скрипте!")
        print("\nИнструкция:")
        print("1. Получите токен бота у @BotFather в Telegram")
        print("2. Узнайте CHAT_ID у @userinfobot или @raw_data_bot")
        print("3. Впишите эти данные в начало скрипта")
        sys.exit(1)

    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        filepath = os.path.join(script_dir, "message.txt")

    print(f" Чтение файла: {filepath}")
    text = read_file(filepath)

    print(f" Длина текста: {len(text)} символов")

    parts = split_message(text)

    if len(parts) > 1:
        print(f"📦 Текст разделен на {len(parts)} частей")

    print(f" Отправка в Telegram...")

    success_count = 0
    for i, part in enumerate(parts, 1):
        if len(parts) > 1:
            print(f"\n[Часть {i}/{len(parts)}]")

        if send_telegram_message(part, BOT_TOKEN, CHAT_ID):
            success_count += 1

    print(f"\n{'=' * 50}")
    print(f" Успешно отправлено: {success_count}/{len(parts)}")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()