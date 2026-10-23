from arq.connections import RedisSettings

from app.config import settings
from app.queue.tasks import process_telegram_message


class WorkerSettings:
    functions = [process_telegram_message]
    redis_settings = RedisSettings.from_dsn(settings.REDIS_URL)
