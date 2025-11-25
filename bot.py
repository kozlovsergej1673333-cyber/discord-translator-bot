import discord
import os
from discord.ext import commands
from googletrans import Translator  # для перевода

# ------------------- Настройки -------------------
TOKEN = os.environ['DISCORD_TOKEN']  # вставь сюда токен бота в кавычках

# ID каналов (числа без кавычек)
RUS_CHANNEL_ID = 1442506603969380486  # русский канал
ENG_CHANNEL_ID = 1442506683342655659  # английский канал

# ------------------- Настройка бота -------------------
intents = discord.Intents.default()
intents.message_content = True  # важно для чтения сообщений
bot = commands.Bot(command_prefix='!', intents=intents)

translator = Translator()  # объект переводчика

# ------------------- Событие запуска -------------------
@bot.event
async def on_ready():
    print(f'Бот {bot.user} запущен!')

# ------------------- Обработка сообщений -------------------
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return  # игнорируем свои сообщения

    # Определяем целевой канал и язык перевода
    if message.channel.id == RUS_CHANNEL_ID:
        target_channel = bot.get_channel(ENG_CHANNEL_ID)
        src_lang, dest_lang = 'ru', 'en'
    elif message.channel.id == ENG_CHANNEL_ID:
        target_channel = bot.get_channel(RUS_CHANNEL_ID)
        src_lang, dest_lang = 'en', 'ru'
    else:
        return  # если сообщение не из нужных каналов, игнорируем

    # ------------------- Перевод текста -------------------
    if message.content:
        translated = (await translator.translate(message.content, src=src_lang, dest=dest_lang)).text
        await target_channel.send(f"{message.author.display_name}: {translated}")

    # ------------------- Пересылка вложений (картинки, файлы) -------------------
    for attachment in message.attachments:
        await target_channel.send(file=await attachment.to_file())

# ------------------- Запуск бота -------------------
bot.run(TOKEN)
