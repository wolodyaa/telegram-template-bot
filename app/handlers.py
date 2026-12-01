from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

import app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Bot-template", reply_markup=kb.reply_main)


@router.message(F.text == "Bot-template")
async def bot_template_inline(message: Message):
    await message.answer("Bot-template", reply_markup=kb.inline_main)


@router.callback_query(F.data == "bot_template")
async def bot_template_callback(callback: CallbackQuery):
    await callback.message.answer("Bot-template")
    await callback.answer()