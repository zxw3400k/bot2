from telethon import TelegramClient, events
import re
import requests
import datetime
import random

# ===== ตั้งค่าตามข้อมูลคุณ =====
api_id = 30896888
api_hash = '445f8d5ae5ebb63aab7bd0ee79f9b442'
login_phone = [
    "+66636860964",   # เบอร์ที่ 1
    "+6699001588"    # เบอร์ที่ 2
]

redeem_phones = [
    "0840525643",
    "0912345678",
    "0998887776"
]


regexx = 'https://gift.truemoney.com/campaign/?v='
image_url = "https://media2.giphy.com/media/dbNpasmnFjbPv85DU9/giphy.gif"
webhook_name = "cybersafe"
webhook_title = "phishing gift"
title_url = "https://cyber-safe.pro"
footer = "https://cyber-safe.pro"

client = TelegramClient('session_name', api_id, api_hash)

@client.on(events.NewMessage)
async def handler(event):
    text = event.raw_text
    if regexx in text:
        try:
            linkgift = text.split(regexx)[-1].split()[0]
            print(f"[!] ตรวจพบ Gift: {linkgift}")

            response = requests.post(
                f"https://gift.truemoney.com/campaign/vouchers/{linkgift}/redeem",
                json={"mobile": redeem_phone, "voucher_hash": linkgift},
                headers={
                    "Accept": "application/json",
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                    "Content-Type": "application/json",
                    "Origin": "https://gift.truemoney.com",
                    "Accept-Language": "en-US,en;q=0.9",
                    "Connection": "keep-alive"
                }
            )

            if response.status_code == 200:
                data = response.json().get("data", {})
                owner = data.get("owner_profile", {}).get("full_name", "Unknown")
                amount = data.get("voucher", {}).get("amount_baht", "Unknown")

                msg = (
                    f"🎁 <b>{webhook_title}</b>\n\n"
                    f"Link: {regexx}{linkgift}\n"
                    f"Received from: {owner}\n"
                    f"Amount: {amount} Baht\n"
                    f"Source: <a href='{title_url}'>{webhook_name}</a>\n"
                    f"Time: {datetime.datetime.utcnow().isoformat()} UTC\n"
                    f"{footer}"
                )
                print(f"[✔] รับสำเร็จ {amount} บาท จาก {owner}")

                # ส่งข้อความตอบกลับใน Telegram (รองรับ HTML)
                await event.reply(msg, parse_mode='html')

            else:
                print(f"[✖] รับ Gift ไม่สำเร็จ ({response.status_code})")
                await event.reply("❌ รับ Gift ไม่สำเร็จหรือถูกใช้ไปแล้ว")

        except Exception as e:
            print(f"[ERROR] {e}")
            await event.reply(f"⚠️ เกิดข้อผิดพลาด: {e}")

async def main():
    await client.start(phone=login_phone)
    print("✅ Logged in Telegram แล้ว กำลังรอข้อความ...")
    await client.run_until_disconnected()

import asyncio
asyncio.run(main())