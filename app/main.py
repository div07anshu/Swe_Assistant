from contextlib import asynccontextmanager

from arq import create_pool
from arq.connections import RedisSettings
from fastapi import FastAPI, Request

from app.database import create_tasks_table
from app.database import task_insertion

from app.config import settings
from app.telegram.models import TelegramUpdate

from pathlib import Path

db_path = Path("data/tasks.sqlite3")
db_path.parent.mkdir(parents=True, exist_ok=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = await create_pool(RedisSettings.from_dsn(settings.REDIS_URL))
    await create_tasks_table(str(db_path))


    yield
    await app.state.redis.aclose()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/webhook")
async def telegram_webhook(request: Request, update: TelegramUpdate):

    if update.message is None:
        return {"ok": True}

    if update.message.text is None:
        return {"ok": True}

    chat_id = update.message.chat.id
    text = update.message.text
    job = await request.app.state.redis.enqueue_job(
        "process_telegram_message",
        chat_id,
        text,
    )
    
    await task_insertion(str(db_path), job.job_id, chat_id, text)


    return {
        "ok": True,
        "job_id": job.job_id,
    }
