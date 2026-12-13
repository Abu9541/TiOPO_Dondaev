import os

# Включаем "безголовый" режим для pygame
os.environ['SDL_VIDEODRIVER'] = 'dummy'

import unittest
from unittest.mock import patch
import pygame
import my_snake


class TestSnakeUnit(unittest.TestCase):
    """Unit-тестирование изолированных компонентов игры."""

    @classmethod
    def setUpClass(cls):
        pygame.init()
        # Изолируем тесты от графического окна
        cls.patcher = patch('pygame.display.set_mode')
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher.stop()
        pygame.quit()

    def test_UT_01_gameobject_init(self):
        """UT-01: Проверка инициализации базового класса GameObject."""
        obj = my_snake.GameObject()
        # Проверяем, что позиция по умолчанию - центр экрана
        self.assertEqual(obj.position, (my_snake.SCREEN_WIDTH // 2, my_snake.SCREEN_HEIGHT // 2))

    def test_UT_02_apple_randomize(self):
        """UT-02: Проверка генерации координат яблока."""
        apple = my_snake.Apple()
        apple.randomize_position()
        x, y = apple.position
        # Проверяем, что координаты кратны размеру сетки и не выходят за пределы
        self.assertEqual(x % my_snake.GRID_SIZE, 0)
        self.assertEqual(y % my_snake.GRID_SIZE, 0)
        self.assertTrue(0 <= x < my_snake.SCREEN_WIDTH)
        self.assertTrue(0 <= y < my_snake.SCREEN_HEIGHT)

    def test_UT_03_snake_reset(self):
        """UT-03: Проверка сброса змейки в начальное состояние."""
        snake = my_snake.Snake()
        snake.length = 5
        snake.direction = my_snake.UP
        snake.next_direction = my_snake.LEFT

        snake.reset()

        self.assertEqual(snake.length, 1)
        self.assertEqual(len(snake.positions), 1)
        self.assertEqual(snake.direction, my_snake.RIGHT)
        self.assertIsNone(snake.next_direction)

    def test_UT_04_snake_update_direction(self):
        """UT-04: Проверка обновления направления."""
        snake = my_snake.Snake()
        snake.next_direction = my_snake.UP
        snake.update_direction()

        self.assertEqual(snake.direction, my_snake.UP)
        self.assertIsNone(snake.next_direction)

    def test_UT_05_snake_move_wrap(self):
        """UT-05: Проверка телепортации через границы экрана."""
        snake = my_snake.Snake()
        # Ставим голову у левого края и движемся влево
        snake.positions = [(0, 100)]
        snake.direction = my_snake.LEFT
        snake.move()

        # Голова должна телепортироваться на правый край
        expected_x = my_snake.SCREEN_WIDTH - my_snake.GRID_SIZE
        self.assertEqual(snake.get_head_position(), (expected_x, 100))

    def test_UT_06_snake_move_collision(self):
        """UT-06: Проверка сброса при столкновении с телом."""
        snake = my_snake.Snake()
        snake.length = 3
        # Змейка закольцована, голова движется на хвост
        snake.positions = [(100, 100), (120, 100), (120, 120)]
        snake.direction = my_snake.RIGHT

        # При движении вправо новая голова (120, 100) совпадет с телом
        snake.move()

        # Должен сработать reset()
        self.assertEqual(snake.length, 1, "Сброс не сработал!")


if __name__ == '__main__':
    unittest.main()
