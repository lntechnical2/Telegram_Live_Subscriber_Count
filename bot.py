# © mrlokaman , @lntechnical
import os
from pyrogram import Client, filters
from pyrogram.errors import FloodWait
import asyncio
ADMIN =int(os.environ.get("ADMIN", 923943045))
TOKEN = os.environ.get("TOKEN", "")

API_ID = int(os.environ.get("API_ID", 12345))

API_HASH = os.environ.get("API_HASH", "")
app = Client(
        "live",
        bot_token=TOKEN,api_hash=API_HASH,
            api_id=API_ID
    )
        
CH_USER_NAME = os.environ.get("CH_USER_NAME", "")

@app.on_message(filters.user(ADMIN) & filters.command("livecount",prefixes=["!","/"]))
async def livecount(client,message):
  last = await client.get_chat_members_count(CH_USER_NAME)
  ms = await message.reply_text(f"Live Telegram Subscriber Counting\n {CH_USER_NAME} - {last}")
  while True :
   await asyncio.sleep(3)
   try:
       count = await client.get_chat_members_count(CH_USER_NAME)
       if count != last:
           await ms.edit(f"Live Telegram Subscriber Counting\n {CH_USER_NAME} - {count}")
           last = count
   except FloodWait as e:
       await asyncio.sleep(getattr(e, 'value', None) or e.x)

app.run()
