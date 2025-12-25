"""
Внутренний watchdog для мониторинга состояния бота
Работает без внешних зависимостей (cron, systemd и т.д.)
"""
import asyncio
import psutil
import os
from datetime import datetime
from loguru import logger


class BotWatchdog:
    """Внутренний watchdog для самопроверки бота"""

    def __init__(self, check_interval: int = 300):
        """
        Args:
            check_interval: Интервал проверки в секундах (по умолчанию 5 минут)
        """
        self.check_interval = check_interval
        self.is_running = False
        self.last_activity = datetime.now()
        self.process = psutil.Process(os.getpid())

    async def start(self):
        """Запуск watchdog"""
        self.is_running = True
        logger.info(f"🔍 Watchdog запущен (проверка каждые {self.check_interval} сек)")

        while self.is_running:
            try:
                await asyncio.sleep(self.check_interval)
                await self._check_health()
            except Exception as e:
                logger.error(f"Ошибка в watchdog: {e}")

    async def _check_health(self):
        """Проверка состояния бота"""
        try:
            # Проверка 1: Использование памяти
            memory_mb = self.process.memory_info().rss / 1024 / 1024

            if memory_mb > 500:
                logger.warning(f"⚠️ Высокое использование памяти: {memory_mb:.1f} MB")

            if memory_mb > 1000:
                logger.error(f"❌ КРИТИЧЕСКОЕ использование памяти: {memory_mb:.1f} MB")
                # Можно добавить очистку кэша или уведомление админу

            # Проверка 2: Время работы
            create_time = datetime.fromtimestamp(self.process.create_time())
            uptime = datetime.now() - create_time
            uptime_hours = uptime.total_seconds() / 3600

            if uptime_hours > 168:  # Больше недели
                logger.info(f"ℹ️ Бот работает уже {uptime_hours:.1f} часов (рекомендуется перезапуск)")

            # Проверка 3: CPU
            cpu_percent = self.process.cpu_percent(interval=1)

            if cpu_percent > 80:
                logger.warning(f"⚠️ Высокая нагрузка CPU: {cpu_percent}%")

            # Логируем нормальное состояние
            logger.debug(
                f"✅ Watchdog: Memory={memory_mb:.1f}MB, "
                f"CPU={cpu_percent}%, Uptime={uptime_hours:.1f}h"
            )

            # Обновляем время последней активности
            self.last_activity = datetime.now()

        except Exception as e:
            logger.error(f"Ошибка проверки состояния: {e}")

    def stop(self):
        """Остановка watchdog"""
        self.is_running = False
        logger.info("🛑 Watchdog остановлен")

    def mark_activity(self):
        """Отметить активность бота (вызывается из обработчиков)"""
        self.last_activity = datetime.now()
