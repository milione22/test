from telethon import TelegramClient
from config import USERBOT_API_ID, USERBOT_API_HASH, USERBOT_SESSION_FILE
import asyncio

async def check_session():
    """Проверка работоспособности сессии UserBot"""
    client = TelegramClient(USERBOT_SESSION_FILE, USERBOT_API_ID, USERBOT_API_HASH)
    
    try:
        await client.start()
        if await client.is_user_authorized():
            me = await client.get_me()
            print(f"✅ Сессия активна!")
            print(f"👤 Пользователь: {me.first_name} {me.last_name or ''}")
            print(f"📛 Username: @{me.username}" if me.username else "📛 Username: не установлен")
            print(f"🆔 ID: {me.id}")
            return True
        else:
            print("❌ Сессия не авторизована!")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False
    finally:
        await client.disconnect()

if __name__ == "__main__":
    print("🔍 Проверка сессии UserBot...")
    success = asyncio.run(check_session())
    if success:
        print("\n🎉 Сессия готова к работе!")
    else:
        print("\n💥 Проблемы с сессией!")
