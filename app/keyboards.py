from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

reply_main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Bot-template")]])

inline_main = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Bot-template", callback_data="bot_template")]])