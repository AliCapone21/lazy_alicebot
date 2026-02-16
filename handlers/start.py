from aiogram import Router, types
from aiogram.filters import CommandStart
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database.models import User
from database.connection import AsyncSessionLocal

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    tg_id = message.from_user.id
    username = message.from_user.username
    full_name = message.from_user.full_name

    async with AsyncSessionLocal() as session:
        # 1. User bazada bor-yo'qligini tekshiramiz
        stmt = select(User).where(User.tg_id == tg_id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()

        if not user:
            # 2. Yangi foydalanuvchi bo'lsa, bazaga qo'shamiz
            new_user = User(
                tg_id=tg_id,
                username=username,
                free_uses=2  # Senga kerakli 2 ta bepul urinish
            )
            session.add(new_user)
            await session.commit()
            
            welcome_text = (
                f"Assalomu alaykum, {full_name}! 👋\n\n"
                f"Logistics RC Parser botiga xush kelibsiz.\n"
                f"Sizda **2 ta bepul** RC tahlil qilish imkoniyati bor.\n\n"
                f"Ishni boshlash uchun har qanday Rate Confirmation (PDF) yuboring."
            )
        else:
            # 3. Eski foydalanuvchi bo'lsa, uning holatini ko'rsatamiz
            status = "Pro ✅" if user.is_pro else f"Bepul ({user.free_uses} ta qoldi) 🆓"
            welcome_text = (
                f"Xush kelibsiz, {full_name}!\n\n"
                f"Sizning holatingiz: **{status}**\n"
                f"RC PDF faylini yuboring, men uni sizga kerakli formatda qayta ishlab beraman."
            )

        await message.answer(welcome_text, parse_mode="Markdown")

@router.message(CommandStart()) # Bu yerga /help yoki boshqa komandalar qo'shish mumkin
async def cmd_help(message: types.Message):
    help_text = (
        "Botdan foydalanish bo'yicha qo'llanma:\n"
        "1. PDF ko'rinishidagi Rate Confirmation yuboring.\n"
        "2. Bot uni tahlil qilib, ma'lumotlarni ajratib oladi.\n"
        "3. O'zingizga qulay formatni sozlash uchun /settings komandasidan foydalaning."
    )
    await message.answer(help_text)