import pytest
from unittest.mock import patch
import my_snake
from my_snake import Snake, Apple, UP, DOWN, LEFT, RIGHT, GRID_SIZE


# Для сброса змейки перед каждым тестом
@pytest.fixture
def snake():
    # Дополняем pygame.display, чтобы тесты не открывали окно
    with patch('pygame.display.set_mode'):
        return Snake()


def test_snake_initialization(snake):
    """Проверка начального состояния змейки (TC-01)"""
    assert snake.length == 1
    assert snake.direction == RIGHT
    assert len(snake.positions) == 1
    assert snake.positions[0] == snake.position


def test_update_direction(snake):
    """Проверка смены направления (TC-02)"""
    snake.next_direction = UP
    snake.update_direction()
    assert snake.direction == UP
    assert snake.next_direction is None


def test_snake_move_normal(snake):
    """Проверка обычного движения (White Box: ветвь без столкновения)"""
    snake.length = 3
    snake.positions = [(40, 40), (20, 40), (0, 40)]
    snake.direction = RIGHT
    snake.move()

    # Голова должна сдвинуться на GRID_SIZE вправо
    assert snake.positions[0] == (40 + GRID_SIZE, 40)
    assert len(snake.positions) == 3
    assert snake.last == (0, 40)  # Хвост удален


def test_snake_move_wrap_around(snake):
    """Проверка телепортации через границы экрана (White Box)"""
    snake.positions = [(my_snake.SCREEN_WIDTH - GRID_SIZE, 40)]
    snake.direction = RIGHT
    snake.move()

    # Голова должна появиться в начале координат по X
    assert snake.positions[0] == (0, 40)


def test_snake_collision_reset(snake):
    """Проверка сброса при столкновении с собой (TC-06)"""
    snake.length = 4
    # Змейка "закольцована", голова врежется в тело
    snake.positions = [(40, 40), (60, 40), (60, 60), (40, 60)]
    snake.direction = RIGHT
    snake.move()

    # Ожидаем сброс (длина 1, позиция по центру)
    assert snake.length == 1
    assert len(snake.positions) == 1


@patch('pygame.event.get')
def test_handle_keys_escape(mock_event_get):
    """Проверка выхода из игры по Esc (TC-07)"""
    import pygame
    mock_event_get.return_value = [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)]

    with pytest.raises(SystemExit):
        my_snake.handle_keys(Snake())