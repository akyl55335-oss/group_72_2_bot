import asyncio
import logging
from handlers import commands, echo, fsm, fsm_add_products
from config import bot, dp
from database import main_db


dp.include_router(router=commands.router_commands)

# Анкета (до эхо!)
dp.include_router(router=fsm.router)
dp.include_router(router=fsm_add_products.router_fsm)

# Эхо
dp.include_router(router=echo.router_echo)


async def main():
    await main_db.create_db()
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())