import os
import telebot
from telebot import types
from keep_alive import keep_alive  # Il file creato dall'AI per l'H24

# Prende il token in sicurezza dai Secrets che hai compilato prima
BOT_TOKEN = os.environ.get('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN non trovato nei Secrets di Replit!")

bot = telebot.TeleBot(BOT_TOKEN)

# Il tuo ID Telegram reale per ricevere le notifiche degli ordini
ID_ARTIGIANO = 65776188 

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn_catalogo = types.KeyboardButton("📸 Vedi Catalogo")
    btn_ordini = types.KeyboardButton("✏️ Ordini Personalizzati")
    btn_info = types.KeyboardButton("📦 Spedizioni e Pagamenti")
    btn_contatti = types.KeyboardButton("💬 Parla con l'Artigiano")
    markup.add(btn_catalogo, btn_ordini, btn_info, btn_contatti)
    
    benvenuto = (
        "Ciao! Benvenuto nel laboratorio digitale! 🌸\n\n"
        "Qui puoi sfogliare le creazioni fatte a mano o richiedere un progetto personalizzato.\n"
        "Usa i pulsanti qui sotto per iniziare!"
    )
    bot.reply_to(message, benvenuto, reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_menu(message):
    if message.text == "📸 Vedi Catalogo":
        didascalia = (
            "🎨 **Le nostre Creazioni** 🎨\n\n"
            "✨ *Grembiule Artigianale RobyLab*\n"
            "🧵 Realizzato a mano con materiali di alta qualità\n"
            "💰 Prezzo: 35,00€\n\n"
            "Ti piace? Clicca su '✏️ Ordini Personalizzati' per richiedere il tuo!"
        )
        
        try:
            with open("grembiule.jpg", "rb") as foto_locale:
                bot.send_photo(message.chat.id, foto_locale, caption=didascalia, parse_mode="Markdown")
        except FileNotFoundError:
            bot.reply_to(message, "Ops! Non ho trovato il file 'grembiule.jpg' nella cartella del bot. Controlla il nome o l'estensione! 🛠️")
        except Exception as e:
            bot.reply_to(message, "Ops! Qualcosa è andato storto nel caricamento della foto. 🛠️")
            
    elif message.text == "✏️ Ordini Personalizzati":
        istruzioni = (
            "✨ **Vuoi un ordine personalizzato?** ✨\n\n"
            "Scrivi pure qui sotto un messaggio descrivendo la tua idea (colori, dimensioni, ecc.).\n\n"
            "✍️ *Nota:* Inizia il messaggio scrivendo la parola **ORDINE:** (esempio: *ORDINE: Vorrei una borsa blu*), così potrò inviarlo direttamente all'artigiano!"
        )
        bot.reply_to(message, istruzioni, parse_mode="Markdown")

    elif message.text == "📦 Spedizioni e Pagamenti":
        bot.reply_to(message, "🚚 Spedizioni in tutta Italia a 7€. Pagamenti via Bonifico o PayPal.")
        
    elif message.text == "💬 Parla con l'Artigiano":
        bot.reply_to(message, "Hai bisogno di aiuto diretto? Puoi scrivermi cliccando qui: @BartoloLN")

    # SE IL MESSAGGIO INIZIA CON "ORDINE:"
    elif message.text.lower().startswith("ordine:"):
        bot.reply_to(message, "Grazie! Ho inoltrato la tua richiesta all'artigiano. Ti ricontatterà prestissimo! ❤️")
        
        username_cliente = message.from_user.username
        link_contatto = f"@{username_cliente}" if username_cliente else "Non impostato"
        
        info_ordine = (
            "🚨 **NUOVO ORDINE RICEVUTO!** 🚨\n\n"
            f"👤 **Cliente:** {message.from_user.first_name} {message.from_user.last_name or ''}\n"
            f"💬 **Contatto Diretto:** {link_contatto}\n"
            f"🆔 **ID Chat cliente:** `{message.chat.id}`\n\n"
            f"📝 **Richiesta:**\n{message.text}"
        )
        
        try:
            bot.send_message(ID_ARTIGIANO, info_ordine, parse_mode="Markdown")
        except Exception as e:
            print(f"Errore nell'invio della notifica: {e}")

    else:
        bot.reply_to(message, "Usa i pulsanti della tastiera per navigare nel menù! 😊")

if __name__ == '__main__':
    import time
    from telebot.apihelper import ApiTelegramException

    keep_alive()
    print("--- BOT ARTIGIANO ONLINE SU REPLIT ---")

    while True:
        try:
            bot.infinity_polling(skip_pending=True)
        except ApiTelegramException as e:
            if e.error_code == 409:
                print("Conflitto 409: altra istanza attiva. Attendo 30 secondi...")
                time.sleep(30)
            else:
                raise
        except Exception:
            time.sleep(5)
