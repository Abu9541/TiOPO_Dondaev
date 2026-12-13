import os

# Включаем "безголовый" режим, чтобы окно игры не открывалось во время тестов
os.environ['SDL_VIDEODRIVER'] = 'dummy'

import unittest
from unittest.mock import patch
import pygame
import my_snake


class TestSnakeAutomation(unittest.TestCase):
    """Класс для автоматизированного тестирования игры Змейка."""

    @classmethod
    def setUpClass(cls):
        """Инициализация pygame перед всеми тестами."""
        pygame.init()
        # Патчим создание окна, чтобы оно не появлялось на экране
        cls.patcher = patch('pygame.display.set_mode')
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        """Очистка ресурсов после всех тестов."""
        cls.patcher.stop()
        pygame.quit()

    def setUp(self):
        """Создание новых объектов перед каждым тестом."""
        self.snake = my_snake.Snake()
        self.apple = my_snake.Apple()

    def test_simulate_keypress(self):
        """Автотест: Имитация нажатия клавиши ВВЕРХ."""
        # Отправляем событие нажатия клавиши в очередь событий Pygame
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP))

        # Вызываем функцию обработки клавиш
        my_snake.handle_keys(self.snake)
        self.snake.update_direction()

        # Проверяем, что направление изменилось на UP
        self.assertEqual(self.snake.direction, my_snake.UP, "Змейка не повернула вверх!")

    def test_simulate_illegal_reverse(self):
        """Автотест: Проверка запрета разворота на 180 градусов."""
        # Змейка по умолчанию движется вправо.
        # Имитируем нажатие клавиши ВЛЕВО.
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT))

        my_snake.handle_keys(self.snake)
        self.snake.update_direction()

        # Направление должно остаться RIGHT (игнорируем ввод)
        self.assertEqual(self.snake.direction, my_snake.RIGHT, "Змейка сделала недопустимый разворот!")

    def test_eating_apple_automated(self):
        """Автотест: Имитация съедания яблока."""
        # Принудительно ставим яблоко прямо перед головой змейки
        head_x, head_y = self.snake.get_head_position()
        self.apple.position = (head_x + my_snake.GRID_SIZE, head_y)

        # Двигаем змейку (симулируем один игровой тик)
        self.snake.move()

        # Логика из main() цикла: если голова на яблоке - растём
        if self.snake.get_head_position() == self.apple.position:
            self.snake.length += 1

        # Проверяем, что длина увеличилась
        self.assertEqual(self.snake.length, 2, "Змейка не выросла после поедания яблока!")


if __name__ == '__main__':
    unittest.main()