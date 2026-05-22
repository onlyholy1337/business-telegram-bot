<div align="center">

# Business Telegram Bot

<p>Скрипт для автоматизации Telegram через Business API</p>

<a href="https://t.me/hatethisproject">
  <img src="https://img.shields.io/badge/Telegram-hatethisproject-black?style=for-the-badge&logo=telegram&logoColor=blueviolet" alt="Telegram Channel">
</a>

<br><br>

</div>

---

## Описание

Бот подключается к Telegram Business-аккаунту и работает как невидимый логгер:

- перехватывает историю сообщений;
- отслеживает удаление сообщений;
- фиксирует редактирование сообщений в реальном времени.

Подходит для сохранения важной информации и контроля "исчезающих" сообщений.

---

## Функционал

- **Перехват подключений**  
  Автоматически регистрирует подключение к бизнес-аккаунту.

- **Логирование изменений**  
  Присылает уведомление с оригинальным текстом, если сообщение было изменено.

  Формат:
  ```text
  Было:
  старый текст

  Стало:
  новый текст
  ```

- **Анти-Удаление**  
  Сохраняет сообщения в кэше и моментально отправляет удалённый текст, если собеседник удалил сообщение.

---

## Технологии

- Python 3.9+
- Aiogram 3.x

---

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/onlyholy1337/business-telegram-bot.git
cd business-telegram-bot
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка токена

Откройте файл `main.py` и замените:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN"
```

на токен вашего бота, полученный через `@BotFather`.

---

## ▶️ Запуск

```bash
python main.py
```

## 📬 Контакты

Telegram: https://t.me/hatethisproject