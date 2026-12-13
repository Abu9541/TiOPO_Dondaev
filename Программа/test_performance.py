import os

os.environ['SDL_VIDEODRIVER'] = 'dummy'  # Отключаем окно игры

import time
import tracemalloc
import unittest
from unittest.mock import patch
import pygame
import my_snake


class TestSnakePerformance(unittest.TestCase):
    """Нефункциональное тестирование: производительность и стресс."""

    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.patcher = patch('pygame.display.set_mode')
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher.stop()
        pygame.quit()

    def test_NFT_01_load_testing(self):
        """NFT-01: Нагрузочное тестирование (стандартная длина)."""
        snake = my_snake.Snake()
        snake.length = 10
        # Заполняем тело змейки
        snake.positions = [(i * my_snake.GRID_SIZE, 100) for i in range(10)]

        iterations = 10000
        start_time = time.perf_counter()

        for _ in range(iterations):
            snake.move()

        end_time = time.perf_counter()
        total_time = end_time - start_time
        avg_time_ms = (total_time / iterations) * 1000

        print(f"\n[NFT-01] Время {iterations} тиков: {total_time:.4f} сек.")
        print(f"[NFT-01] Среднее время 1 тика: {avg_time_ms:.6f} мс")

        # Проверяем, что один тик занимает меньше 16 мс (цель для 60 FPS)
        self.assertLess(avg_time_ms, 16.0, "Ошибка: Тик занимает слишком много времени!")

    def test_NFT_02_stress_testing(self):
        """NFT-02 и NFT-03: Стресс-тестирование (экстремальная длина) и память."""
        tracemalloc.start()

        snake = my_snake.Snake()
        snake.length = 500  # Экстремальная нагрузка
        snake.positions = [(i * my_snake.GRID_SIZE % my_snake.SCREEN_WIDTH,
                            (i * my_snake.GRID_SIZE) // my_snake.SCREEN_WIDTH * my_snake.GRID_SIZE) for i in range(500)]

        start_mem = tracemalloc.get_traced_memory()[0]

        iterations = 5000
        start_time = time.perf_counter()

        for _ in range(iterations):
            snake.move()

        end_time = time.perf_counter()
        total_time = end_time - start_time
        avg_time_ms = (total_time / iterations) * 1000

        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        mem_diff_kb = (current_mem - start_mem) / 1024

        print(f"\n[NFT-02] Стресс-тест ({iterations} тиков, длина 500):")
        print(f"[NFT-02] Среднее время 1 тика: {avg_time_ms:.6f} мс")
        print(f"[NFT-03] Прирост памяти: {mem_diff_kb:.2f} КБ (Пик: {peak_mem / 1024:.2f} КБ)")

        self.assertLess(avg_time_ms, 16.0, "Ошибка: Стресс-тест провален, система зависла!")
        self.assertLess(mem_diff_kb, 500, "Ошибка: Подозрение на утечку памяти!")


if __name__ == '__main__':
    unittest.main()
