"""
Создание тестовых данных для демонстрации
"""
from datetime import datetime, timedelta
from database.crud import create_promocode
from loguru import logger


async def create_test_promocodes(session):
    """Создать тестовые промокоды"""

    test_promos = [
        {
            'shop_name': 'OZON',
            'code': 'OZON2024',
            'description': 'Скидка 20% на первый заказ в OZON',
            'discount_value': '20%',
            'discount_percent': 20.0,
            'conditions': 'Для новых пользователей',
            'expiry_date': datetime.now() + timedelta(days=30),
            'category': 'Электроника',
            'shop_url': 'https://ozon.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Wildberries',
            'code': 'WB500',
            'description': '500 рублей на первый заказ от 2000 рублей',
            'discount_value': '500₽',
            'discount_percent': None,
            'conditions': 'Минимальная сумма заказа 2000₽',
            'expiry_date': datetime.now() + timedelta(days=15),
            'category': 'Мода и одежда',
            'shop_url': 'https://wildberries.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Яндекс.Маркет',
            'code': 'MARKET50',
            'description': 'Скидка 50% на электронику',
            'discount_value': '50%',
            'discount_percent': 50.0,
            'conditions': 'На товары из категории Электроника',
            'expiry_date': datetime.now() + timedelta(days=7),
            'category': 'Электроника',
            'shop_url': 'https://market.yandex.ru',
            'is_hot': True,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'AliExpress',
            'code': 'ALI2024',
            'description': 'Скидка 15% на всё при заказе от $50',
            'discount_value': '15%',
            'discount_percent': 15.0,
            'conditions': 'Минимальная сумма заказа $50',
            'expiry_date': datetime.now() + timedelta(days=20),
            'category': 'Разное',
            'shop_url': 'https://aliexpress.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Lamoda',
            'code': 'FASHION30',
            'description': 'Скидка 30% на одежду и обувь',
            'discount_value': '30%',
            'discount_percent': 30.0,
            'conditions': 'На весь ассортимент одежды',
            'expiry_date': datetime.now() + timedelta(days=10),
            'category': 'Мода и одежда',
            'shop_url': 'https://lamoda.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'DNS',
            'code': 'DNS777',
            'description': 'Скидка 777₽ на смартфоны',
            'discount_value': '777₽',
            'discount_percent': None,
            'conditions': 'На смартфоны от 20000₽',
            'expiry_date': datetime.now() + timedelta(days=14),
            'category': 'Электроника',
            'shop_url': 'https://dns-shop.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'М.Видео',
            'code': 'MVIDEO2024',
            'description': 'Кэшбэк 10% на всю технику',
            'discount_value': '10%',
            'discount_percent': 10.0,
            'conditions': 'Кэшбэк бонусами на следующую покупку',
            'expiry_date': datetime.now() + timedelta(days=25),
            'category': 'Электроника',
            'shop_url': 'https://mvideo.ru',
            'is_hot': False,
            'is_new': False,
            'is_active': True
        },
        {
            'shop_name': 'Летуаль',
            'code': 'BEAUTY40',
            'description': 'Скидка 40% на косметику',
            'discount_value': '40%',
            'discount_percent': 40.0,
            'conditions': 'На избранные бренды косметики',
            'expiry_date': datetime.now() + timedelta(days=5),
            'category': 'Красота и здоровье',
            'shop_url': 'https://letu.ru',
            'is_hot': True,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Детский мир',
            'code': 'KIDS2024',
            'description': 'Скидка 25% на игрушки',
            'discount_value': '25%',
            'discount_percent': 25.0,
            'conditions': 'На все игрушки в наличии',
            'expiry_date': datetime.now() + timedelta(days=12),
            'category': 'Детские товары',
            'shop_url': 'https://detmir.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'СпортМастер',
            'code': 'SPORT50',
            'description': 'Скидка 50% на спортивную обувь',
            'discount_value': '50%',
            'discount_percent': 50.0,
            'conditions': 'На кроссовки и кеды',
            'expiry_date': datetime.now() + timedelta(days=8),
            'category': 'Спорт и отдых',
            'shop_url': 'https://sportmaster.ru',
            'is_hot': True,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Читай-город',
            'code': 'BOOK2024',
            'description': 'Скидка 20% на все книги',
            'discount_value': '20%',
            'discount_percent': 20.0,
            'conditions': 'На весь ассортимент книг',
            'expiry_date': datetime.now() + timedelta(days=18),
            'category': 'Книги и медиа',
            'shop_url': 'https://chitai-gorod.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
        {
            'shop_name': 'Перекрёсток',
            'code': 'PEREK500',
            'description': 'Скидка 500₽ на доставку продуктов',
            'discount_value': '500₽',
            'discount_percent': None,
            'conditions': 'При заказе от 3000₽',
            'expiry_date': datetime.now() + timedelta(days=7),
            'category': 'Продукты',
            'shop_url': 'https://perekrestok.ru',
            'is_hot': False,
            'is_new': True,
            'is_active': True
        },
    ]

    created = 0
    for promo_data in test_promos:
        try:
            await create_promocode(session, **promo_data)
            created += 1
            logger.info(f"Создан тестовый промокод: {promo_data['shop_name']} - {promo_data['code']}")
        except Exception as e:
            logger.warning(f"Ошибка создания промокода {promo_data['code']}: {e}")

    logger.info(f"Создано {created} тестовых промокодов")
    return created
