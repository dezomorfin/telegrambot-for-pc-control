import webbrowser
import subprocess
from telebot import TeleBot
from config import TOKEN, my_id, gif_url, tor_path, desktop_file
from keyboard import markup
import os

bot = TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def run(message):
    if message.from_user.id == my_id:
        bot.send_animation(message.chat.id, gif_url)
        bot.send_message(message.chat.id, 'Hello!', reply_markup=markup)
    else:
        pass

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'github':
        webbrowser.open('https://github.com/dezomorfin')
    elif call.data == 'tor':
        subprocess.run(['bash', tor_path])
    elif call.data == 'zen':
        subprocess.run(['bash', 'zen-browser'])
    elif call.data == 'txt':
        msg = bot.send_message(call.message.chat.id,  'Write text to save: ')
        bot.register_next_step_handler(msg, text_file)

@bot.message_handler()
def text_file(message):
    text = message.text
    desktop = os.path.join(os.path.expanduser('~'), desktop_file)
    file_path = os.path.join(desktop, 'hello.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(text)
    bot.send_message(message.chat.id, f'File saved in {file_path}')






bot.polling(none_stop=True)