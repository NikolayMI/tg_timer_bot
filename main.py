import os
from dotenv import load_dotenv
import ptbot
from pytimeparse import parse


def render_progressbar(total, iteration, prefix='', suffix='', length=30, fill='█', zfill='░'):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)


def notify_progress(secs_left, chat_id, message_id, total_seconds, bot):
    passed_seconds = total_seconds - secs_left
    bar = render_progressbar(total_seconds, passed_seconds)
    
    if secs_left == 0:
        text = "Время вышло!"
    else:
        text = "Осталось {} секунд\n{}".format(secs_left, bar)
        
    bot.update_message(chat_id, message_id, text)


def start_timer(chat_id, text, bot):
    seconds = parse(text)
    message_id = bot.send_message(chat_id, "Таймер запущен...")
    bot.create_countdown(
        seconds, 
        notify_progress, 
        chat_id=chat_id, 
        message_id=message_id, 
        total_seconds=seconds, 
        bot=bot
    )


def handle_message(chat_id, text, bot):
    start_timer(chat_id, text, bot)

def main():
    load_dotenv()
    token = os.getenv("TG_TOKEN")
    bot = ptbot.Bot(token)
    
    
        
    bot.reply_on_message(lambda chat_id, text: handle_message(chat_id, text, bot))
    bot.run_bot()


if __name__ == '__main__':
    main()
