"""
Система уведомлений пользователей
"""
import asyncio
from typing import List
from aiogram import Bot
from loguru import logger

from config import config


async def send_new_promos_notification(users: List, promocodes: List):
    """
    Отправка уведомлений о новых промокодах
    """
    from main import bot  # Импорт внутри функции чтобы избежать циклических импортов

    if not users or not promocodes:
        return

    # Формируем красивое сообщение
    message = "🎊 <b>В нашем магазине новые промокоды!</b> 🎊\n\n"
    message += f"Добавлено <b>{len(promocodes)}</b> свежих предложений!\n\n"

    # Группируем по магазинам
    shops = {}
    hot_deals = []

    for promo in promocodes:
        shop_name = promo.shop_name if hasattr(promo, 'shop_name') else promo.get('shop_name', 'Неизвестно')

        if shop_name not in shops:
            shops[shop_name] = []
        shops[shop_name].append(promo)

        # Собираем горячие предложения
        is_hot = promo.is_hot if hasattr(promo, 'is_hot') else promo.get('is_hot', False)
        if is_hot:
            hot_deals.append(promo)

    # Показываем горячие предложения
    if hot_deals:
        message += "🔥 <b>Горячие предложения:</b>\n"
        for i, promo in enumerate(hot_deals[:3], 1):
            shop_name = promo.shop_name if hasattr(promo, 'shop_name') else promo.get('shop_name', 'Неизвестно')
            discount = promo.discount_value if hasattr(promo, 'discount_value') else promo.get('discount_value', '')
            description = promo.description if hasattr(promo, 'description') else promo.get('description', '')

            message += f"   {i}. <b>{shop_name}</b> - {discount}\n"
            if description:
                message += f"      {description[:60]}...\n"
        message += "\n"

    # Показываем топ магазины
    message += "🏪 <b>Новые промокоды от:</b>\n"
    for i, (shop_name, promos) in enumerate(list(shops.items())[:5], 1):
        message += f"   {i}. {shop_name} ({len(promos)} шт.)\n"

    if len(shops) > 5:
        message += f"   ...и еще {len(shops) - 5} магазинов!\n"

    message += "\n💎 Не упустите выгоду! Используйте /start чтобы посмотреть все"

    # Отправляем порциями
    batch_size = config.NOTIFICATION_BATCH_SIZE
    for i in range(0, len(users), batch_size):
        batch = users[i:i + batch_size]

        tasks = []
        for user in batch:
            # Проверяем настройки пользователя
            if not user.notify_new_promos:
                continue

            task = send_notification_to_user(
                bot,
                user.telegram_id,
                message
            )
            tasks.append(task)

        # Отправляем batch
        await asyncio.gather(*tasks, return_exceptions=True)

        # Небольшая задержка между батчами
        if i + batch_size < len(users):
            await asyncio.sleep(1)

    logger.info(f"Отправлено уведомлений о новых промокодах: {len(users)}")


async def send_hot_promos_notification(users: List, promocodes: List):
    """
    Отправка уведомлений о горячих предложениях
    """
    from main import bot

    if not users or not promocodes:
        return

    message = "🔥 <b>ГОРЯЧИЕ ПРЕДЛОЖЕНИЯ!</b> 🔥\n\n"
    message += "Скидки более 30%!\n\n"

    for i, promo in enumerate(promocodes[:3], 1):
        message += f"{i}. <b>{promo.shop_name}</b>\n"
        message += f"   💰 {promo.discount_value}\n"
        message += f"   📝 {promo.description[:50]}...\n\n"

    message += "⚡ Не упустите выгоду!\n"
    message += "📱 /start - смотреть все"

    batch_size = config.NOTIFICATION_BATCH_SIZE
    for i in range(0, len(users), batch_size):
        batch = users[i:i + batch_size]

        tasks = []
        for user in batch:
            if not user.notify_hot_promos:
                continue

            task = send_notification_to_user(
                bot,
                user.telegram_id,
                message
            )
            tasks.append(task)

        await asyncio.gather(*tasks, return_exceptions=True)

        if i + batch_size < len(users):
            await asyncio.sleep(1)

    logger.info(f"Отправлено уведомлений о горячих предложениях: {len(users)}")


async def send_notification_to_user(bot: Bot, telegram_id: int, message: str):
    """
    Отправка уведомления конкретному пользователю
    """
    try:
        await bot.send_message(
            chat_id=telegram_id,
            text=message,
            parse_mode="HTML"
        )
    except Exception as e:
        logger.warning(f"Не удалось отправить уведомление пользователю {telegram_id}: {e}")


async def broadcast_message(bot: Bot, users: List, message: str):
    """
    Рассылка сообщения всем пользователям (для админа)
    """
    success_count = 0
    fail_count = 0

    batch_size = config.NOTIFICATION_BATCH_SIZE
    for i in range(0, len(users), batch_size):
        batch = users[i:i + batch_size]

        for user in batch:
            try:
                await bot.send_message(
                    chat_id=user.telegram_id,
                    text=message,
                    parse_mode="HTML"
                )
                success_count += 1
            except Exception as e:
                logger.warning(f"Ошибка отправки {user.telegram_id}: {e}")
                fail_count += 1

            await asyncio.sleep(0.05)  # Небольшая задержка

        # Задержка между батчами
        if i + batch_size < len(users):
            await asyncio.sleep(1)

    logger.info(f"Рассылка завершена. Успешно: {success_count}, Ошибок: {fail_count}")

    return success_count, fail_count
