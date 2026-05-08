import os
import asyncio
from fastapi import FastAPI, HTTPException
from telethon import TelegramClient
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.types import ChannelParticipantsAdmins
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()

app = FastAPI(title="Telegram Info Scraper")

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
SESSION_STRING = os.getenv("SESSION_STRING") # রেন্ডারের জন্য সেশন স্ট্রিং ব্যবহার করা ভালো

client = TelegramClient('session', int(API_ID), API_HASH)

@app.on_event("startup")
async def startup_event():
    await client.connect()

@app.get("/scan")
async def get_tg_info(username: str):
    try:
        # ইউজার ডাটা ফেচ করা
        user = await client.get_entity(username)
        full_user = await client(GetFullUserRequest(user))
        
        # রেজাল্ট বক্স ফরম্যাট
        result = {
            "status": "Success",
            "tools_info": {
                "tool_name": "Cyber Team Help",
                "owner": "SHADOW JOKER",
                "version": "1.0.2"
            },
            "user_details": {
                "full_name": f"{user.first_name} {user.last_name if user.last_name else ''}".strip(),
                "chat_id": user.id,
                "username": f"@{user.username}" if user.username else "N/A",
                "phone": user.phone if user.phone else "Hidden/Private",
                "bio": full_user.full_user.about if full_user.full_user.about else "No Bio Found",
                "location": "Location access restricted by Telegram API", # টেলিগ্রাম এপিআই সরাসরি লোকেশন দেয় না
                "is_bot": user.bot,
                "verified": user.verified
            }
        }
        return result

    except Exception as e:
        return {
            "status": "Error",
            "message": str(e),
            "credit": "Cyber Team Help | Owner: SHADOW JOKER"
        }

@app.on_event("shutdown")
async def shutdown_event():
    await client.disconnect()
