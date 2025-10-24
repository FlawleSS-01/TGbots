from pyrogram import Client, filters
from pyrogram.errors import FloodWait, BadRequest
import requests
from bs4 import BeautifulSoup as bs
from time import *
import random

app = Client("my_account", api_id=17497107, api_hash='9dfd92425befa31a4e7d26fc6688d173')
@app.on_message(filters.command("type", prefixes=".") & filters.me)
def type(_, msg):
    orig_text = msg.text.replace(".type ", '')
    text = orig_text
    pr = ""
    symbol = "|"
    while (pr != orig_text):
        try:
            msg.edit(pr + symbol)
            sleep(0.001)
            pr = pr + text[0]
            text = text[1:]
            msg.edit(pr)
            sleep(0.05)
        except FloodWait as e:
            sleep(e.x)

# Команда взлома пентагона
@app.on_message(filters.command("hack", prefixes=".") & filters.me)
def hack(_, msg):
    perc = 0
    while (perc < 100):
        try:
            text = "👮‍ Взлом пентагона в процессе ..." + str(perc) + "%"
            msg.edit(text)

            perc += random.randint(1, 3)
            sleep(0.1)

        except FloodWait as e:
            sleep(e.x)

    msg.edit("🟢 Пентагон успешно взломан!")
    sleep(3)

    msg.edit("👽 Поиск секретных данных об НЛО ...")
    perc = 0

    while (perc < 100):
        try:
            text = "👽 Поиск секретных данных об НЛО ..." + str(perc) + "%"
            msg.edit(text)

            perc += random.randint(1, 5)
            sleep(0.15)

        except FloodWait as e:
            sleep(e.x)

    msg.edit("🦖 Найдены данные о существовании динозавров на земле!")

@app.on_message(filters.command("delete", prefixes=".") & filters.me)
#удаление сообщения
def delete(_, msg):
    orig_text = msg.text.replace(".delete ", "")
    symbol = "|"
    text = orig_text
    sleep(1)
    while len(text) >= 2:
        try:
            text += symbol
            a = text.index('|')
            text = text.replace(text[a - 1], '')
            sleep(0.1)
            msg.edit(text)
            sleep(0.1)
            if len(text) <= 3:
                text = "|"
                break
        except FloodWait as e:
            sleep(e.x)
        except BadRequest:
            pass

    #ответ
    sleep(1)
    msg.edit("...")
    answ = "Удаление сообщения завершено!"
    pr = ""
    while pr != answ:
        try:
            msg.edit(pr + symbol)
            sleep(0.001)
            pr += answ[0]
            answ = answ[1:]
            msg.edit(pr)
            sleep(0.0001)
        except FloodWait as e:
            sleep(e.x)
        except IndexError:
            break
        except BadRequest:
            break

#парсер анекдота с сайта
@app.on_message(filters.command("anekdot", prefixes=".") & filters.me)
def anekdot(_, msg):
    msg.edit("Секунду, загружаю анекдот...")
    sleep(1)
    url = "https://nekdo.ru/random/"
    r = requests.get(url)
    soup = bs(r.text, features="html.parser")
    anekdots = soup.find("div", class_="text").text
    anekdots.split("\n")
    msg.edit(anekdots + ' 😁')


app.run()
