from src.bot.core import TelegramBot
from src.config.settings import Settings


def test_telegram_bot_constructs_and_registers_handlers():
    # covers: A1
    settings = Settings(_env_file=None, telegram_bot_token="123456:TEST-fake-token")

    bot = TelegramBot(settings)

    assert sum(len(h) for h in bot.application.handlers.values()) == 6
