"""
Глобальное хранилище состояний бота
"""
from typing import Dict, Any
from aiogram.types import Message


class BotStateStorage:
    """Хранилище последних сообщений бота для каждого пользователя и глобальных объектов"""

    def __init__(self):
        self._last_messages: Dict[int, Message] = {}
        self._global_storage: Dict[str, Any] = {}

    def save_message(self, user_id: int, message: Message):
        """Сохранить последнее сообщение бота для пользователя"""
        self._last_messages[user_id] = message

    def get_message(self, user_id: int) -> Message:
        """Получить последнее сообщение бота для пользователя"""
        return self._last_messages.get(user_id)

    def delete_message(self, user_id: int):
        """Удалить сохраненное сообщение"""
        if user_id in self._last_messages:
            del self._last_messages[user_id]

    async def edit_or_send(self, user_id: int, new_message: Message, text: str, **kwargs):
        """Изменить последнее сообщение или отправить новое"""
        last_msg = self.get_message(user_id)

        # Удаляем сообщение пользователя
        try:
            await new_message.delete()
        except:
            pass

        # Пробуем изменить последнее сообщение
        if last_msg:
            try:
                await last_msg.edit_text(text, **kwargs)
                return last_msg
            except:
                # Если не получилось изменить, отправляем новое
                pass

        # Отправляем новое сообщение
        bot_msg = await new_message.answer(text, **kwargs)
        self.save_message(user_id, bot_msg)
        return bot_msg

    def set(self, key: str, value: Any):
        """Сохранить глобальное значение"""
        self._global_storage[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Получить глобальное значение"""
        return self._global_storage.get(key, default)

    def delete(self, key: str):
        """Удалить глобальное значение"""
        if key in self._global_storage:
            del self._global_storage[key]


# Глобальный экземпляр
bot_storage = BotStateStorage()
