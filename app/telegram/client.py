import httpx
from httpx import Response
from typing import Optional, Dict, Any
from app.config import settings


class TelegramClient:
    def __init__(self, token: str):
        self.base_url = f"https://api.telegram.org/bot{token}"

    async def send_message(
        self, chat_id: int, text: str, parse_mode: Optional[str] = None
    ):
        payload = {
            "chat_id": chat_id,
            "text": text,
        }

        if parse_mode:
            payload["parse_mode"] = parse_mode

        async with httpx.AsyncClient() as client:
            response = await client.post(f"{self.base_url}/sendMessage", json=payload)

        response.raise_for_status()
        return response.json()


telegram_client = TelegramClient(settings.TELEGRAM_BOT_TOKEN)
