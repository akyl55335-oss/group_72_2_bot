from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


router_fsm = Router()

class Addroudct(StatesGroup):
    name = State()
    price = State()
    description = State()



@router_fsm.message(Command("add"))
async def start_add(message: Message, state: FSMContext):
    await state.set_state(Addroudct.name)
    await message.answer("Название товара?")