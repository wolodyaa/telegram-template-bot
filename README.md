# 🤖 Aiogram 3 Bot Template

A clean, minimalistic, and ready-to-use starter template for creating Telegram bots using **Aiogram 3**. 

Save time on boilerplate code and start writing your bot's business logic right away. Perfect for beginners and experienced developers looking for a solid foundation.

## ✨ Features
* **Ready-to-use Structure:** Clean separation of handlers, keyboards, and configuration.
* **Reply Keyboard:** Basic reply keyboard implementation.
* **Inline Keyboard:** Basic inline keyboard implementation with callback query handling.
* **Async/Await:** Properly configured asynchronous entry point.

## 📁 Project Structure
* `main.py` — Entry point, bot initialization, and polling.
* `app/handlers.py` — Command, message, and callback query handlers.
* `app/keyboards.py` — Reply and inline keyboards.
* `assets/config.py` — Configuration file for your bot token.

## ⚙️ How to Run Locally
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install aiogram
3. Change TOKEN in **config.py** to your token from BotFather
