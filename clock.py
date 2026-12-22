import os
import time
import asyncio
from datetime import datetime, timezone, timedelta
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.errors import FloodWaitError
from telethon.tl.functions.account import UpdateProfileRequest

api_id = int(os.environ["API_ID"])
api_hash = os.environ["API_HASH"]
session_str = os.environ["SESSION_STRING"]

tehran_tz = timezone(timedelta(hours=3, minutes=30))
MAX_RUNTIME_SECONDS = 5 * 3600 + 20 * 60

def to_bold(text: str) -> str:
    table = str.maketrans("0123456789", "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗")
    return text.translate(table)

async def main():
    start_time = time.time()
    last_sent = ""

    async with TelegramClient(StringSession(session_str), api_id, api_hash) as client:
        print("Clock started!")

        while time.time() - start_time < MAX_RUNTIME_SECONDS:
            try:
                if not client.is_connected():
                    await client.connect()

                now_dt = datetime.now(tehran_tz)
                now_str = now_dt.strftime("%H:%M")

                if now_str != last_sent:
                    bold_time = to_bold(now_str)
                    await client(UpdateProfileRequest(
                        first_name="⚚",
                        last_name=bold_time
                    ))
                    last_sent = now_str
                    print("Updated:", now_str)

                sleep_seconds = 60 - datetime.now(tehran_tz).second
                await asyncio.sleep(sleep_seconds)

            except FloodWaitError as e:
                print(f"FloodWait: waiting {e.seconds} seconds")
                await asyncio.sleep(e.seconds + 5)

            except Exception as e:
                print("Error:", e)
                await asyncio.sleep(30)

if __name__ == "__main__":
    asyncio.run(main())
