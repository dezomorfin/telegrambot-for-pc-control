from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

markup = InlineKeyboardMarkup(row_width=1)

github_button = InlineKeyboardButton('Github', callback_data='github')
tor_button = InlineKeyboardButton('Tor Browser', callback_data='tor')
zen_button = InlineKeyboardButton('Zen Browser', callback_data='zen')
txt_button = InlineKeyboardButton('Make txt file', callback_data='txt')

markup.row(github_button, tor_button)
markup.row(zen_button, txt_button)