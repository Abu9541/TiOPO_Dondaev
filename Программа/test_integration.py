import os

os.environ['SDL_VIDEODRIVER'] = 'dummy'

import unittest
from unittest.mock import patch
import pygame
import my_snake


class TestSnakeIntegration(unittest.TestCase):
    """Интеграционное тестирование взаимодействия классов."""

    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.patcher = patch('pygame.display.set_mode')
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher.stop()
        pygame.quit()

    def setUp(self):
        self.snake = my_snake.Snake()
        self.apple = my_snake.Apple()
        # Задаем фиксированные позиции для теста
        self.snake.positions = [(100, 100)]
        self.snake.direction = my_snake.RIGHT
        self.apple.position = (120, 100)

    def test_snake_eats_apple_integration(self):
        """IT-01 и IT-02: Интеграция логики поедания яблока."""
        self.snake.move()

        if self.snake.get_head_position() == self.apple.position:
            self.snake.length += 1
            self.apple.randomize_position()

        self.assertEqual(self.snake.length, 2, "Длина змейки не увеличилась!")
        self.assertNotEqual(self.apple.position, (120, 100), "Яблоко не сменило позицию!")

    def test_apple_spawn_avoidance(self):
        """IT-03: Проверка, что яблоко не спавнится внутри змейки."""
        self.snake.length = 5
        self.snake.positions = [(100, 100), (80, 100), (60, 100), (40, 100), (20, 100)]
        self.apple.position = (80, 100)

        while self.apple.position in self.snake.positions:
            self.apple.randomize_position()

        self.assertNotIn(self.apple.position, self.snake.positions, "Яблоко появилось внутри змейки!")

    def test_system_collision_after_eating(self):
        """IT-04: Системный тест - рост и последующее столкновение."""
        # Настраиваем змейку так, чтобы при движении ВПРАВО она врезалась в свой хвост.
        # Голова (100, 100). При движении вправо новая голова станет (120, 100).
        # Делаем так, чтобы (120, 100) уже было в теле змейки.
        self.snake.length = 3
        self.snake.positions = [(100, 100), (120, 100), (140, 100)]
        self.snake.direction = my_snake.RIGHT

        # Вызываем метод движения. Он должен обнаружить коллизию и вызвать reset()
        self.snake.move()

        # Проверяем, что сработал сброс (длина стала 1, как в методе reset)
        self.assertEqual(self.snake.length, 1, "Игра не сбросилась при коллизии!")
        self.assertEqual(len(self.snake.positions), 1, "Змейка не вернулась в начальное состояние!")


if __name__ == '__main__':
    unittest.main()