import requests
import random
import sys
import time
import telebot
import speedtest
import psutil
import json
import platform
from datetime import datetime, timedelta
from telebot import types  # Importing types for keyboards
from getuseragent import UserAgent
from rich import print
from rich.panel import Panel

print("running......")
# Get user inputs for Telegram token and user ID
TELEGRAM_TOKEN = "7749720623:AAFVJempVNy8v7J7sFsrAxfxt-YbhwcAWoE"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

VVIP_USERS = [6282628908 ,7202245315]

# Dictionary to hold user expiration data
user_expiration = {}
# Dictionary to hold user balances
user_balances = {}

# Load user data from config.txt
def load_users():
    try:
        with open('config.txt', 'r') as f:
            for line in f:
                user_id, expiration, balance = line.strip().split(',')
                user_expiration[int(user_id)] = datetime.fromisoformat(expiration)
                user_balances[int(user_id)] = float(balance)
    except FileNotFoundError:
        with open('config.txt', 'w') as f:
            pass  # Create the file if it doesn't exist

# Save user data to config.txt
def save_users():
    with open('config.txt', 'w') as f:
        for user_id, expiration in user_expiration.items():
            balance = user_balances.get(user_id, 0.0)
            f.write(f"{user_id},{expiration.isoformat()},{balance}\n")

# Add user with expiration and initial balance
def add_user(user_id, days_valid, initial_balance=0.0):
    expiration_date = datetime.now() + timedelta(days=days_valid)
    user_expiration[user_id] = expiration_date
    user_balances[user_id] = initial_balance
    save_users()  # Save to file
    return f"""=====ADD USER SUCCES=====\nUSER:{user_id}\nEXPIRED:{expiration_date}\nSALDO:{initial_balance}\n=====THANKS ORDER====="""

# Check if user is valid
def is_user_valid(user_id):
    if user_id in user_expiration:
        if datetime.now() < user_expiration[user_id]:
            return True
        else:
            del user_expiration[user_id]  # Remove expired user
            del user_balances[user_id]  # Remove balance for expired user
            save_users()  # Save changes to file
    return False

# Function to display text with a delay
def slow_type(text):
    for char in text + '\n':
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(30 / 2000)

@bot.message_handler(commands=['start'])
def handle_start(message):
    user_id = message.from_user.id
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name if message.from_user.last_name else ""
    username = message.from_user.username if message.from_user.username else "Tidak ada username"

    if is_user_valid(user_id):
        # Get device information
        architecture = platform.architecture()[0]
        ram = psutil.virtual_memory()
        total_ram = ram.total / (1024 ** 3)  # Convert bytes to GB
        available_ram = ram.available / (1024 ** 3)  # Convert bytes to GB
        
        # Get user balance
        balance = user_balances.get(user_id, 0.0)

        # Create an information message
        info_message = (
            f"=========================================\n"
            f"**Informasi Pengguna**:\n"
            f"🆔 User ID: {user_id}\n"
            f"👤 Nama: {first_name} {last_name}\n"
            f"👤 Username: {username}\n"
            f"👤 USER: VIP\n"
            f"💰 Saldo: {balance:.2f}\n"
            f"=========================================\n"
            f"**Informasi Server**:\n"
            f"🖥️ Arsitektur: {architecture}\n"
            f"🖥️ Total RAM: {total_ram:.2f} GB\n"
            f"🖥️ RAM Tersedia: {available_ram:.2f} GB\n"
            f"⏲️ Waktu Bergabung: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"=========================================\n"
        )
        
        bot.send_message(message.chat.id, info_message, parse_mode='Markdown')
        slow_type("Bot By Nork (GCG OFFICIAL)")

        # Create inline keyboard withboo two buttons
        markup = types.InlineKeyboardMarkup()
        button_restart = types.InlineKeyboardButton('RESTART SARVER', callback_data='restart')
        button_report = types.InlineKeyboardButton('2M UB', callback_data='report')
        button_boost = types.InlineKeyboardButton('1M UB', callback_data='like_sender')
        button_speed = types.InlineKeyboardButton('900JT UB ', callback_data='speed')
        button_speed2 = types.InlineKeyboardButton('800JT UB ', callback_data='speed2')
        button_speed3 = types.InlineKeyboardButton('700JT UB ', callback_data='speed3')
        button_speed4 = types.InlineKeyboardButton('600JT UB ', callback_data='speed4')
        button_speed5 = types.InlineKeyboardButton('500JT UB ', callback_data='speed5')
        button_speed6 = types.InlineKeyboardButton('400JT UB ', callback_data='speed6')
        button_speed7 = types.InlineKeyboardButton('300JT UB ', callback_data='speed7')
        button_speed8 = types.InlineKeyboardButton('200JT UB ', callback_data='speed8')
        button_speed9 = types.InlineKeyboardButton('100JT UB ', callback_data='speed9')
        button_speed10 = types.InlineKeyboardButton('50JT UB ', callback_data='speed10')
        button_speed11 = types.InlineKeyboardButton('30JT UB ', callback_data='speed11')
        button_speed12 = types.InlineKeyboardButton('10JT UB ', callback_data='speed12')
        button_hapus = types.InlineKeyboardButton('HAPUS AKUN BUSSID VVIP ', callback_data='hapus')
        button_speed13 = types.InlineKeyboardButton('150JT UB ', callback_data='speed13')
        button_speed14 = types.InlineKeyboardButton('40JT UB ', callback_data='speed14')
        button_speed15 = types.InlineKeyboardButton('20JT UB ', callback_data='speed15')
        button_speed16 = types.InlineKeyboardButton('5JT UB ', callback_data='speed16')
        
        markup.row(button_restart)
        markup.row(button_report, button_boost, button_speed)
        markup.row(button_speed2, button_speed3, button_speed4)
        markup.row(button_speed5, button_speed6, button_speed7)
        markup.row(button_speed8, button_speed13, button_speed9)
        markup.row(button_speed10, button_speed14, button_speed11)
        markup.row(button_speed15, button_speed12, button_speed16)
        
        
        markup.row(button_hapus)
        

  

        # Send message with inline keyboard
        bot.send_message(message.chat.id, "Choose an action:", reply_markup=markup)
    
        
    else:
        bot.send_message(message.chat.id, "MAAF ANDA BELUM BERHA MENG AKSES BOT KAMI")
        

@bot.message_handler(commands=['check_balance'])
def check_balance(message):
    user_id = message.from_user.id
    if is_user_valid(user_id):
        balance = user_balances.get(user_id, 0.0)
        balance_message = f"💰 Saldo Anda: {balance:.2f}"
        bot.send_message(message.chat.id, balance_message, parse_mode='Markdown')
    else:
        bot.send_message(message.chat.id, "Anda tidak memiliki akses atau akun Anda telah kedaluwarsa.", parse_mode='Markdown')

@bot.message_handler(commands=['add_balance'])
def add_balance(message):
    user_id = message.from_user.id
    if is_user_valid(user_id):
        # Example: Add a fixed amount to the user's balance
        amount_to_add = 10.0  # This can be modified to accept user input
        user_balances[user_id] = user_balances.get(user_id, 0.0) + amount_to_add
        save_users()  # Save changes to file
        bot.send_message(message.chat.id, f"💰 Anda telah menambahkan {amount_to_add:.2f} ke saldo Anda.", parse_mode='Markdown')
    else:
        bot.send_message(message.chat.id, "Anda tidak memiliki akses atau akun Anda telah kedaluwarsa.", parse_mode='Markdown')
@bot.message_handler(commands=['puss'])
def send_message_to_all(message):
    if message.from_user.id in VVIP_USERS:  # Pastikan hanya pemilik yang bisa mengirim pesan
        # Mengambil teks setelah perintah /puss
        message_text = message.text[len('/puss '):]  # Mengambil teks setelah '/puss '

        if not message_text:  # Jika tidak ada teks yang diberikan
            bot.send_message(message.chat.id, "Silakan masukkan pesan yang ingin dikirim setelah perintah /puss.")
            return
        
        # Mengirim pesan ke setiap pengguna yang terdaftar
        for user_id in user_expiration.keys():
            try:
                bot.send_message(user_id, message_text)
                print(f"Pesan berhasil dikirim ke {user_id}")
            except Exception as e:
                print(f"Gagal mengirim pesan ke {user_id}: {e}")
    else:
        bot.send_message(message.chat.id, "Hanya pemilik bot yang dapat mengirim pesan ke semua pengguna.")

@bot.message_handler(commands=['adduser'])
def handle_add_user(message):
    if message.from_user.id in VVIP_USERS:  # Check if the sender is the owner
        try:
            _, user_id, days_valid, initial_balance = message.text.split()
            user_id = int(user_id)
            days_valid = int(days_valid)
            initial_balance = float(initial_balance)  # Convert balance to float
            response = add_user(user_id, days_valid, initial_balance)
            bot.send_message(message.chat.id, response)
        except ValueError:
            bot.send_message(message.chat.id, "Format salah. Gunakan: /adduser <user_id> <days_valid> <initial_balance>")
    else:
        bot.send_message(message.chat.id, "Hanya pemilik bot yang dapat menambahkan pengguna.")


@bot.message_handler(commands=['checkuser'])
def handle_check_user(message):
    if message.from_user.id in VVIP_USERS:  # Check if the sender is the owner
        try:
            user_id = int(message.text.split()[1])
            if is_user_valid(user_id):
                bot.send_message(message.chat.id, f"User  ID {user_id} masih valid.")
            else:
                bot.send_message(message.chat.id, f"User  ID {user_id} sudah tidak valid.")
        except (IndexError, ValueError):
            bot.send_message(message.chat.id, "Format salah. Gunakan: /checkuser <user_id>")
    else:
        bot.send_message(message.chat.id, "Hanya pemilik bot yang dapat memeriksa pengguna.")

# Load users when the bot starts



        

import json
import requests

@bot.callback_query_handler(func=lambda call: True)
def handle_callback_query(call):
    user_id = call.from_user.id
    if is_user_valid(user_id):
        balance = user_balances.get(user_id, 0.0)

        if call.data == 'report':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, process_target_username, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'like_sender':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, kuras, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed, cost)  # Pass cost to the next function
            else:
              bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed2':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed2, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed3':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed3, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed4':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed4, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed5':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed5, cost)  # Pass cost to the next function
            else:
              bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed6':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed6, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed7':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed7, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed8':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed8, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed9':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed9, cost)  # Pass cost to the next function
            else:
              bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed10':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed10, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed11':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed11, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed12':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed12, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed13':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed13, cost)  # Pass cost to the next function
            else:
              bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed14':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed14, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed15':
            cost = 5.0  # Define the cost for the report action
            if balance >= cost:
                user_balances[user_id] -= cost
                save_users()  # Save changes to file
                msg = bot.send_message(call.message.chat.id, "➥ 𝙴𝚗𝚝𝚎𝚛 𝚃𝚘𝚔𝚎𝚗 𝙸𝚍:")
                bot.register_next_step_handler(msg, speed15, cost)  # Pass cost to the next function
            else:
                bot.send_message(call.message.chat.id, "❌ Saldo Anda tidak cukup untuk melakukan tindakan ini.")
    if call.data == 'speed16':
            cost = 5.0  # Define the cost for the report action
      
