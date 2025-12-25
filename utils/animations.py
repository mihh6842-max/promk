"""
Анимации и красивые сообщения
"""
import asyncio
from typing import Optional
from aiogram import Bot
from aiogram.types import Message


async def loading_animation(
    message: Message,
    text: str = "Загрузка",
    duration: float = 2.0
) -> Message:
    """
    Анимация загрузки
    """
    frames = [
        f"{text} ⏳",
        f"{text} ⌛",
        f"{text} ⏳",
    ]

    msg = await message.answer(frames[0])

    iterations = int(duration / 0.5)
    for i in range(iterations):
        await asyncio.sleep(0.5)
        await msg.edit_text(frames[i % len(frames)])

    return msg


async def success_animation(message: Message, text: str = "Готово!"):
    """Анимация успеха"""
    frames = [
        f"✓ {text}",
        f"✅ {text}",
    ]

    msg = await message.answer(frames[0])
    await asyncio.sleep(0.3)
    await msg.edit_text(frames[1])

    return msg


async def copy_animation(bot: Bot, chat_id: int, message_id: int):
    """Анимация копирования промокода"""
    try:
        # Показываем анимацию
        await bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="📋 Копирование..."
        )
        await asyncio.sleep(0.3)

        await bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="✅ Промокод скопирован!\n\n🎉 Применяйте его в магазине!"
        )

    except Exception:
        pass


def format_promocode_card(promo, is_favorite: bool = False) -> str:
    """
    Форматирование карточки промокода
    """
    # Заголовок с магазином
    card = f"🏪 <b>{promo.shop_name.upper()}</b>\n\n"

    # Горячее предложение
    if promo.is_hot:
        card += f"🔥 <b>ГОРЯЧЕЕ ПРЕДЛОЖЕНИЕ!</b>\n\n"

    # Скидка
    if promo.discount_value:
        card += f"💰 Скидка: <b>{promo.discount_value}</b>\n\n"

    # Описание
    card += f"📝 {promo.description}\n\n"

    # Промокод
    card += f"🎫 Промокод: <code>{promo.code}</code>\n\n"

    # Условия
    if promo.conditions:
        card += f"📋 {promo.conditions}\n\n"

    # Срок действия
    if promo.expiry_date:
        card += f"📅 Действует до: {promo.expiry_date.strftime('%d.%m.%Y')}\n\n"

    # Категория
    card += f"📂 {promo.category}"

    # Метки
    labels = []
    if promo.is_new:
        labels.append("✨ НОВЫЙ")
    if is_favorite:
        labels.append("⭐ ИЗБРАННОЕ")

    if labels:
        card += f"\n\n{' • '.join(labels)}"

    return card


def format_promo_list_item(promo, index: int) -> str:
    """Форматирование элемента списка промокодов"""
    icon = "🔥" if promo.is_hot else "📌"
    new_badge = " ✨NEW" if promo.is_new else ""

    text = f"{index}. {icon} <b>{promo.shop_name}</b>{new_badge}\n"

    if promo.discount_value:
        text += f"   💰 {promo.discount_value}"

    text += f"\n   📝 {promo.description[:50]}..."

    return text


def format_stats_message(stats: dict) -> str:
    """Форматирование статистики"""
    msg = "📊 <b>СТАТИСТИКА БОТА</b>\n\n"

    msg += f"📦 Всего промокодов: <b>{stats['total_promos']}</b>\n"
    msg += f"✨ Новых промокодов: <b>{stats['new_promos']}</b>\n"
    msg += f"🏪 Магазинов: <b>{stats['total_shops']}</b>\n\n"

    msg += f"👥 Пользователей: <b>{stats['total_users']}</b>\n"
    msg += f"🔔 Подписанных: <b>{stats['subscribed_users']}</b>\n\n"

    if stats.get('top_shops'):
        msg += "🏆 <b>ТОП-5 МАГАЗИНОВ:</b>\n"
        for i, (shop, count) in enumerate(stats['top_shops'][:5], 1):
            msg += f"{i}. {shop} - {count} промокодов\n"

    return msg


def welcome_message() -> str:
    """Приветственное сообщение"""
    msg = "👋 <b>Добро пожаловать в PromoBot!</b>\n\n"
    msg += "🎁 Я помогу вам найти лучшие промокоды\n"
    msg += "и скидки из тысяч магазинов!\n\n"

    msg += "✨ <b>Возможности:</b>\n"
    msg += "• 🏪 Промокоды от сотен магазинов\n"
    msg += "• 🔥 Горячие предложения со скидками >30%\n"
    msg += "• 🔔 Уведомления о новых промокодах\n"
    msg += "• ⭐ Избранные промокоды\n"
    msg += "• 🔍 Быстрый поиск\n\n"

    msg += "📱 Выберите действие в меню ниже:"

    return msg


def help_message() -> str:
    """Справка"""
    msg = "ℹ️ <b>СПРАВКА</b>\n\n"

    msg += "🎯 <b>Как пользоваться:</b>\n\n"

    msg += "1️⃣ <b>Поиск промокодов</b>\n"
    msg += "   • По магазину в разделе 🏪 Магазины\n"
    msg += "   • По категории в 📂 Категории\n"
    msg += "   • Через 🔍 Поиск по ключевым словам\n\n"

    msg += "2️⃣ <b>Использование промокода</b>\n"
    msg += "   • Нажмите на промокод\n"
    msg += "   • Скопируйте код (📋)\n"
    msg += "   • Перейдите в магазин (🔗)\n"
    msg += "   • Примените код при оформлении\n\n"

    msg += "3️⃣ <b>Избранное</b>\n"
    msg += "   • Добавьте промокод в ⭐ Избранное\n"
    msg += "   • Быстрый доступ к нужным кодам\n\n"

    msg += "4️⃣ <b>Уведомления</b>\n"
    msg += "   • Включите 🔔 Подписку\n"
    msg += "   • Получайте новые промокоды первыми\n"
    msg += "   • Настройте типы уведомлений\n\n"

    msg += "💡 <b>Совет:</b> Промокоды обновляются\n"
    msg += "каждые 6 часов автоматически!\n\n"

    msg += "❓ Вопросы? Используйте /help"

    return msg


def shimmer_text(text: str, step: int = 0) -> str:
    """
    Shimmer эффект для текста (для loading)
    """
    chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    char = chars[step % len(chars)]
    return f"{char} {text}"


def progress_bar(current: int, total: int, length: int = 10) -> str:
    """Прогресс-бар"""
    filled = int(length * current / total)
    bar = "█" * filled + "░" * (length - filled)
    percent = int(100 * current / total)
    return f"[{bar}] {percent}%"


# Эмодзи для различных состояний
EMOJI = {
    'loading': '⏳',
    'success': '✅',
    'error': '❌',
    'warning': '⚠️',
    'info': 'ℹ️',
    'fire': '🔥',
    'new': '✨',
    'star': '⭐',
    'search': '🔍',
    'bell': '🔔',
    'shop': '🏪',
    'category': '📂',
    'favorite': '💖',
    'copy': '📋',
    'link': '🔗',
    'share': '📤',
    'gift': '🎁',
    'money': '💰',
    'calendar': '📅',
    'document': '📝',
}
