import time
import os
from dotenv import load_dotenv
from scraper.monitor import GameMonitor
from telegram_bot.bot import TelegramBot

load_dotenv()

TOKEN = os.getenv('TELEGRAM_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')


def main():
    print('🚀 Iniciando BOT observador da Roleta Brasileira (Playtech)...')
    print('📍 Site: https://geralbet.bet.br/games/playtech/roleta-brasileira')
    print('⚠️  IMPORTANTE: Este bot NÃO faz apostas, apenas OBSERVA o DOM.\n')

    monitor = GameMonitor()
    bot = TelegramBot(TOKEN, CHAT_ID)

    monitor.start()

    try:
        while True:
            numero = monitor.watch()
            if numero:
                msg = f'🎲 Novo número: {numero}'
                print(msg)
                bot.enviar(msg)
            time.sleep(0.5)  # Reduzido para capturar números mais rapidamente

    except KeyboardInterrupt:
        print("\n⛔ Encerrando bot...")
        monitor.stop()


if __name__ == '__main__':
    main()
