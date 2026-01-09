import telebot, os
from telebot import types

images = os.listdir("images")
bot = telebot.TeleBot("8546169679:AAFD3hOnA6VSMzrKCwafMyAP0Ge-YuXrtjs")
num = 0
def board():
    buttons = types.InlineKeyboardMarkup()
    left_button = types.InlineKeyboardButton("<", callback_data="left")
    right_button = types.InlineKeyboardButton(">", callback_data="right")
    exit_button = types.InlineKeyboardButton("Закрыть", callback_data="exit")
    middle_button = types.InlineKeyboardButton(f"1/{len(images) // 2}", callback_data="middle")
    buttons.add(left_button, middle_button, right_button)
    buttons.add(exit_button)
    return buttons


@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Приветствую тебя!")

@bot.message_handler(commands=['photo'])
def photo(message):
    with open(f"images/{images[0]}", "rb") as file:
        bot.send_photo(message.chat.id, file, reply_markup=board())

@bot.callback_query_handler(func=lambda otvet: True)
def callback(otvet):
    global num
    if otvet.data == "right":
        num += 1
        if 0 <= num < len(images):
            bot.delete_message(chat_id=otvet.message.chat.id, message_id=otvet.message.message_id)
            with open(f"images/{images[num]}", "rb") as file:
                bot.send_photo(otvet.message.chat.id, file, reply_markup=board())
        else:
            bot.answer_callback_query(otvet.id, text="Вы посмотрели все изображения")

    elif otvet.data == "left":
        num -= 1
        if num > 0:
            bot.delete_message(chat_id=otvet.message.chat.id, message_id=otvet.message.message_id)
            with open(f"images/{images[num]}", "rb") as file:
                bot.send_photo(otvet.message.chat.id, file, reply_markup=board())
        else:
            bot.answer_callback_query(otvet.id, text="Это самое первое изображение")
    elif otvet.data == "exit": 
        bot.delete_message(chat_id=otvet.message.chat.id, message_id=otvet.message.message_id)
           
       

bot.polling(non_stop=True)