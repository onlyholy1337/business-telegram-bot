import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import BusinessConnection, BusinessMessagesDeleted, Message

BOT_TOKEN = "@BotFather"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

huevoe_hranilishe: dict[tuple[int, int], str] = {}
hozyaeva: dict[str, int] = {}


@dp.business_connection()
async def pisya_konnekt(conn: BusinessConnection) -> None:
    if conn.is_enabled:
        hozyaeva[conn.id] = conn.user.id
        await bot.send_message(conn.user.id, "ура канект пойман урааа еее 67 67")
    else:
        hozyaeva.pop(conn.id, None)


@dp.business_message()
async def popa_kaka(msg: Message) -> None:
    text = msg.text or msg.caption
    if not text:
        return
    who = (
        f"@{msg.from_user.username}"
        if msg.from_user and msg.from_user.username
        else (msg.from_user.full_name if msg.from_user else "?")
    )
    huevoe_hranilishe[(msg.chat.id, msg.message_id)] = f"[{who}] {text}"


@dp.edited_business_message()
async def zalupa(msg: Message) -> None:
    owner = hozyaeva.get(msg.business_connection_id)
    if owner is None:
        return
    key = (msg.chat.id, msg.message_id)
    bilo = huevoe_hranilishe.get(key, "(не успел запомнить)")
    stalo = msg.text or msg.caption or "(не текст)"
    await bot.send_message(
        owner,
        f"✏️ ОТРЕДАЧЕНО в чате с {msg.chat.full_name}\nБыло: {bilo}\nСтало: {stalo}",
    )
    huevoe_hranilishe[key] = f"[ред.] {stalo}"


@dp.deleted_business_messages()
async def huyandex(event: BusinessMessagesDeleted) -> None:
    owner = hozyaeva.get(event.business_connection_id)
    if owner is None:
        return
    for mid in event.message_ids:
        text = huevoe_hranilishe.pop((event.chat.id, mid), None)
        if text is None:
            continue
        await bot.send_message(
            owner,
            f"🔥 УДАЛЕНО в чате с {event.chat.full_name}\n{text}",
        )


async def glavni_huy() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(glavni_huy())
