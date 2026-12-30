import asyncio
import aiohttp
from aiogram import Bot
from config import TOKEN
from services.withdrawals import verificar_retiros_sugo
from utils import api

async def main():
    bot = Bot(token=TOKEN)
    try:
        # Inicializar sesión HTTP para las consultas API
        async with aiohttp.ClientSession() as session:
            api.session = session
            # Ejecutar verificación de retiros
            await verificar_retiros_sugo(bot)
    finally:
        api.session = None
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())