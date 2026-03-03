import pygame
import pygame.font
import sys
import os
pygame.init()

SCREEN_WIDTH = 781
SCREEN_HEIGHT = 735
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("game")

# Добавь ЭТОТ КОД после создания экрана (после pygame.display.set_caption)

# --- НАСТРОЙКА ШРИФТА ---
# попробуем загрузить стандартный шрифт
THECOLORS = {
    "aliceblue": (240, 248, 255, 255),
    "antiquewhite": (250, 235, 215, 255),
    "antiquewhite1": (255, 239, 219, 255),
    "antiquewhite2": (238, 223, 204, 255),
    "antiquewhite3": (205, 192, 176, 255),
    "antiquewhite4": (139, 131, 120, 255),
    "aqua": (0, 255, 255, 255),
    "aquamarine": (127, 255, 212, 255),
    "aquamarine1": (127, 255, 212, 255),
    "aquamarine2": (118, 238, 198, 255),
    "aquamarine3": (102, 205, 170, 255),
    "aquamarine4": (69, 139, 116, 255),
    "azure": (240, 255, 255, 255),
    "azure1": (240, 255, 255, 255),
    "azure3": (193, 205, 205, 255),
    "azure2": (224, 238, 238, 255),
    "azure4": (131, 139, 139, 255),
    "beige": (245, 245, 220, 255),
    "bisque": (255, 228, 196, 255),
    "bisque1": (255, 228, 196, 255),
    "bisque2": (238, 213, 183, 255),
    "bisque3": (205, 183, 158, 255),
    "bisque4": (139, 125, 107, 255),
    "black": (0, 0, 0, 255),
    "blanchedalmond": (255, 235, 205, 255),
    "blue": (0, 0, 255, 255),
    "blue1": (0, 0, 255, 255),
}

RED = (255, 0, 0)
GREEN = (0, 255, 0)

# --- НАСТРОЙКА ШРИФТА ---
try:
    # Сначала пробуем загрузить системный шрифт
    font = pygame.font.SysFont("comicsans", 24)  # None - стандартный шрифт, 24 - размер
    small_font = pygame.font.SysFont("comicsans", 20)  # Для вопросов поменьше
    print("Шрифты успешно загружены!")

    # Проверяем, что шрифты работают - создаем тестовый текст
    test_surf = font.render("Тест", 1, GREEN)
    print(f"Тестовый текст создан, размер: {test_surf.get_size()}")

except Exception as e:
    print(f"Ошибка при загрузке шрифта: {e}")
    # Создаем запасной вариант
    font = pygame.font.Font(None, 24)
    small_font = pygame.font.Font(None, 20)


# Функция для рисования текста с переносом строк
def draw_text(surface, text, x, y, font, color=(255, 255, 255)):
    """Рисует текст на поверхности, разбивая на строки по словам"""
    if not text:  # Если текст пустой, ничего не делаем
        return 0

    words = text.split(' ')
    lines = []
    current_line = ""

    # Рисуем каждую строку
    y_offset = 0
    for line in lines:
        if line.strip():  # Проверяем, что строка не пустая
            text_surface = font.render(line, True, color)
            surface.blit(text_surface, (x, y + y_offset))
            y_offset += font.get_height()

    return y_offset

office_background = pygame.image.load('images/background/office.jpg')
# Хорошим тоном будет преобразовать картинку для более быстрой отрисовки
# (метод convert() делает это)
office_background = office_background.convert()
# Масштабируем фон под размер нашего окна, если картинка другого размера
office_background = pygame.transform.scale(office_background, (SCREEN_WIDTH, SCREEN_HEIGHT))

# ИНВЕНТАРЬ
# Это просто список. В нем будут названия предметов.
inventory = []

# Загружаем картинку письма для инвентаря
letter_icon = pygame.image.load('images/items/letter_icon.png').convert_alpha()
NEW_WIDTH = 90
NEW_HEIGHT = 80
letter_icon = pygame.transform.scale(letter_icon, (NEW_WIDTH, NEW_HEIGHT))
# Позиция иконки в инвентаре
inventory_x = 570
inventory_y = 20

# ЗАГРУЗКА ПЕРСОНАЖЕЙ
detective_img = pygame.image.load('images/characters/person.png').convert_alpha()
# convert_alpha() - тоже преобразование, но для картинок с прозрачностью (PNG)
NEW_WIDTH = 164
NEW_HEIGHT = 164
detective_img = pygame.transform.scale(detective_img, (NEW_WIDTH, NEW_HEIGHT))

messenger_img = pygame.image.load('images/characters/bro.png').convert_alpha()
NEW_WIDTH = 75
NEW_HEIGHT = 125
messenger_img = pygame.transform.scale(messenger_img, (NEW_WIDTH, NEW_HEIGHT))

# ПОЗИЦИИ ПЕРСОНАЖЕЙ
# Следователь сидит за столом.
detective_x = 70
detective_y = 270

# Посыльный изначально в кабинете.
messenger_start_x = 480
messenger_start_y = 500
messenger_x = messenger_start_x
messenger_y = messenger_start_y

# Скорость движения посыльного (пикселей за кадр)
messenger_speed = 3

messenger_moving = True

# СИСТЕМА ДИАЛОГА
# inactive - диалог не начат
# intro - бро говорит вступительную речь
# questions - мы выбираем вопросы
# outro - бро говорит прощальную речь и уходит
dialog_state = "inactive"

# Текущий текст, который говорит бро
current_message = ""

# Какой вопрос сейчас выбран (для ответа)
current_question_index = -1

# Структура диалога
dialog_data = {
    "intro": "Привет, для тебя появилось новое задание. Для тебя это будет шансом показать себя",

    "questions": [
        {
            "question": "Что за задание?",
            "answer": "Да так. Дело о пропаже охранника в пиццерии. Мелочь, считай."
        },
        {
            "question": "Кто его нашел?",
            "answer": "Уборщица утром. Говорит, что дневник светился в темноте."
        },
        {
            "question": "Почему именно я?",
            "answer": "Начальство сказало, что это дело только для вас. Слишком странное для обычных следователей."
        }
    ],

    "outro": "Держите письмо с деталями. Удачи вам! А мне пора возвращаться."
}

# Список для хранения кнопок вопросов (прямоугольников)
question_buttons = []
question_texts = []

# Позиция для списка вопросов
questions_start_y = 350

# Флаг, показывающий, можно ли кликать на вопросы
questions_active = False

# Позиция для текста диалога
dialog_text_x = 50
dialog_text_y = 450  # Текст внизу экрана

# Параметры для текста
text_color = (255, 255, 255)  # Белый
background_color = (0, 0, 0)  # Черный

# Шрифт для текста (создадим позже)
font = None

# ГЛАВНЫЙ ЦИКЛ
running = True
while running:
    # обработка событий pygame.QUIT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            # ОБРАБОТКА КЛИКА МЫШИ
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # 1 - левая кнопка мыши
                # Получаем координаты клика
                mouse_x, mouse_y = event.pos

                # Создаем прямоугольник (Rect) вокруг посыльного.
                # Rect - это встроенная хуйня в Pygame для хранения координат и размера.
                messenger_rect = pygame.Rect(messenger_x, messenger_y, messenger_img.get_width(),
                                             messenger_img.get_height())




            if event.button == 3:  # Правая кнопка мыши
                mouse_x, mouse_y = event.pos
                print(f"Правый клик: ({mouse_x}, {mouse_y})")
                # 1. Клик по посыльному (только если диалог не активен)
                messenger_rect = pygame.Rect(messenger_x, messenger_y,
                                             messenger_img.get_width(), messenger_img.get_height())

                if messenger_rect.collidepoint(mouse_x,
                                               mouse_y) and not messenger_moving and dialog_state == "inactive":
                    # Начинаем диалог!
                    dialog_state = "intro"
                    current_message = dialog_data["intro"]
                    print("Начало диалога")

                # 2. Клик по вопросам (если активны)
                if dialog_state == "questions" and questions_active:
                    for i, button in enumerate(question_buttons):
                        if button.collidepoint(mouse_x, mouse_y):
                            # Нашли, на какой вопрос кликнули
                            current_question_index = i
                            # Показываем ответ на вопрос
                            current_message = dialog_data["questions"][i]["answer"]
                            print(f"Выбран вопрос: {dialog_data['questions'][i]['question']}")

                            # Можно убрать этот вопрос, но для простоты оставим все
                            break

    # ДВИЖЕНИЕ
    triggered_x = 170
    triggered_y = 310
    moving_x = False
    moving_y = True
    if messenger_moving:
        if messenger_y > triggered_y:
            messenger_y -= messenger_speed
        else:
            messenger_moving_y = False
            messenger_moving_x = True
        if messenger_x > triggered_x and messenger_y <= triggered_y:
            messenger_x -= messenger_speed
        else:
            messenger_moving_x = False
            messenger_moving_y = False
        if messenger_x <= 170 and messenger_y <= 310:
            messenger_moving = False
            print("Кутакбаш здесь.")
            # Разворачиваем картинку по горизонтали (flip)
            messenger_img_flipped = pygame.transform.flip(messenger_img, True, False)

        # --- ЛОГИКА ДИАЛОГА ---
    if dialog_state == "intro":
        # Показываем вступительную речь
        # Когда игрок нажмет любую клавишу, перейдем к вопросам
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:  # Если нажат пробел
            dialog_state = "questions"
            questions_active = True
            current_message = "Задавайте вопросы:"

            # Создаем кнопки для вопросов
            question_buttons = []
            y_pos = questions_start_y
            for q_data in dialog_data["questions"]:
                # Для каждого вопроса создаем прямоугольник
                text_width, text_height = small_font.size(q_data["question"])
                button_rect = pygame.Rect(50, y_pos, text_width + 10, text_height + 5)
                question_buttons.append(button_rect)
                y_pos += text_height + 15  # Отступ между вопросами
    elif dialog_state == "questions":
        # Проверяем, все ли вопросы заданы или игрок хочет выйти
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:  # Если нажат ESC - выходим из диалога
            dialog_state = "outro"
            current_message = dialog_data["outro"]
            questions_active = False

    elif dialog_state == "outro":
        # Прощальная речь, потом даем письмо и посыльный уходит
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:  # Нажимаем пробел, чтобы закончить
            # Даем письмо
            if "letter" not in inventory:
                inventory.append("letter")
                print("Письмо получено!")

            # Посыльный уходит
            messenger_moving = True # Заставим его двигаться обратно
            triggered_x = 514
            triggered_y = 594
            moving_x = True
            moving_y = False
            if messenger_moving:
                if messenger_x < triggered_x:
                    messenger_x -= messenger_speed
                else:
                    messenger_moving_y = True
                    messenger_moving_x = False
                if messenger_y < triggered_y and messenger_x >= triggered_x:
                    messenger_y -= messenger_speed
                    print("Кутакбаш ушел.")
                else:
                    messenger_moving_x = False
                    messenger_moving_y = False
                if messenger_x >= 514 and messenger_y >= 594:
                    messenger_moving = False
                    print("Кутакбаш ушел.")
                    # Разворачиваем картинку по горизонтали (flip)
                    messenger_img_flipped = pygame.transform.flip(messenger_img, True, False)
            messenger_speed = 3  # Сделаем побыстрее

            # Завершаем диалог
            dialog_state = "inactive"
            current_message = ""
            # Разворачиваем направление движения (посыльный пойдет направо)
            # Для этого в логике движения нужно будет проверять направление

    # ОТРИСОВКА
    # Рисуем фон (нижний слой)
    screen.blit(office_background, (0, 0))
    screen.blit(detective_img, (detective_x, detective_y))
    screen.blit(messenger_img, (messenger_x, messenger_y))

    # ОТРИСОВКА ИНВЕНТАРЯ
    # Если в инвентаре есть письмо, рисуем его иконку
    if "letter" in inventory:
        screen.blit(letter_icon, (inventory_x, inventory_y))
        # Сюда подпись "письмо" потом

    # --- ОТРИСОВКА ДИАЛОГА ---
    if dialog_state != "inactive" and current_message:
        # Рисуем полупрозрачный фон для текста
        dialog_bg = pygame.Surface((750, 150))
        dialog_bg.set_alpha(180)  # Полупрозрачность
        dialog_bg.fill((0, 0, 0))
        screen.blit(dialog_bg, (25, dialog_text_y - 10))

        # Рисуем текст сообщения
        draw_text(screen, current_message, dialog_text_x, dialog_text_y, font, text_color)

        # --- ОТРИСОВКА ВОПРОСОВ (если мы в режиме вопросов) ---
        if dialog_state == "questions" and questions_active:
            y_pos = questions_start_y
            for i, q_data in enumerate(dialog_data["questions"]):
                # Если это выбранный вопрос и у него есть ответ
                if i == current_question_index:
                    # Рисуем вопрос зеленым
                    text_surface = small_font.render(q_data["question"], True, (100, 255, 100))
                else:
                    # Рисуем вопрос обычным цветом
                    text_surface = small_font.render(q_data["question"], True, text_color)

                screen.blit(text_surface, (55, y_pos))
                y_pos += small_font.get_height() + 15

            # Подсказка для выхода
            hint_text = "Нажмите ESC чтобы закончить разговор"
            hint_surface = small_font.render(hint_text, True, (200, 200, 200))
            screen.blit(hint_surface, (dialog_text_x, 540))
    # ПОДСКАЗКА ДЛЯ ПРОДОЛЖЕНИЯ (во время речи)
    if dialog_state in ["intro", "outro"]:
        hint_text = "Нажмите ПРОБЕЛ чтобы продолжить"
        hint_surface = small_font.render(hint_text, True, (200, 200, 200))
        screen.blit(hint_surface, (dialog_text_x, 540))

    # обновление экрана pygame.display.flip()
    pygame.display.flip()

# завершение игры
pygame.quit()