import subprocess
import time
import psutil
import os
import sys


def test_desktop_app_resources():
    """Автотест: Мониторинг ресурсов десктопного приложения."""
    print("Запуск приложения 'Змейка'...")

    # Запускаем игру как отдельный системный процесс
    # Используем sys.executable, чтобы запустить игру тем же интерпретатором Python
    process = subprocess.Popen([sys.executable, "my_snake.py"])

    try:
        # Ждем 2 секунды, чтобы приложение полностью инициализировалось (pygame.init)
        time.sleep(2)

        # Получаем объект процесса для мониторинга
        p = psutil.Process(process.pid)

        # Замеряем потребление ресурсов в течение 5 секунд (10 итераций по 0.5 сек)
        print("Сбор метрик (5 секунд)...")
        cpu_usages = []
        mem_usages = []

        for _ in range(10):
            # cpu_percent возвращает нагрузку с момента последнего вызова
            cpu = p.cpu_percent(interval=0.5)
            mem = p.memory_info().rss / (1024 * 1024)  # Перевод в Мегабайты
            cpu_usages.append(cpu)
            mem_usages.append(mem)

        avg_cpu = sum(cpu_usages) / len(cpu_usages)
        avg_mem = sum(mem_usages) / len(mem_usages)

        print(f"\n--- РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ ДЕСКТОП-ПРИЛОЖЕНИЯ ---")
        print(f"Средняя нагрузка на CPU: {avg_cpu:.2f}%")
        print(f"Среднее потребление RAM: {avg_mem:.2f} MB")

        # Проверки (Ассерты)
        # 1. Игра не должна потреблять больше 100 MB памяти для такой простой логики
        assert avg_mem < 100, f"Ошибка: Приложение потребляет слишком много памяти ({avg_mem} MB)!"

        # 2. Игра не должна грузить процессор на 100% (допустим порог до 30% для 1 ядра)
        assert avg_cpu < 30, f"Ошибка: Слишком высокая нагрузка на CPU ({avg_cpu}%)!"

        print("Тест пройден успешно. Приложение работает стабильно.")

    finally:
        # Обязательно закрываем приложение после теста, даже если тест упал
        print("Закрытие приложения...")
        process.terminate()
        process.wait()


if __name__ == '__main__':
    test_desktop_app_resources()
