import pygame

# Инициализация
pygame.init()

# Настройки окна
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint - Shapes & Colors")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Системные переменные
current_color = BLACK
draw_mode = 'pencil'  # Режимы: pencil, rect, circle, eraser
start_pos = None      # Для фиксации точки начала рисования фигур
drawing = False

# Поверхность для рисования (чтобы фигуры не исчезали)
canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(WHITE)

def draw_menu():
    # Простая инструкция на экране
    font = pygame.font.SysFont("Arial", 18)
    text = font.render("Keys: R-Red, G-Green, B-Blue, K-Black | 1-Pencil, 2-Rect, 3-Circle, 4-Eraser | C-Clear", True, BLACK)
    pygame.draw.rect(screen, (200, 200, 200), (0, 0, WIDTH, 30))
    screen.blit(text, (10, 5))

running = True
while running:
    screen.fill(WHITE)
    screen.blit(canvas, (0, 0)) # Отображаем то, что уже нарисовано
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # 4. Выбор цвета и режимов через клавиатуру
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r: current_color = RED
            elif event.key == pygame.K_g: current_color = GREEN
            elif event.key == pygame.K_b: current_color = BLUE
            elif event.key == pygame.K_k: current_color = BLACK
            elif event.key == pygame.K_1: draw_mode = 'pencil'
            elif event.key == pygame.K_2: draw_mode = 'rect'
            elif event.key == pygame.K_3: draw_mode = 'circle'
            elif event.key == pygame.K_4: draw_mode = 'eraser'
            elif event.key == pygame.K_c: canvas.fill(WHITE) # Очистить холст

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            start_pos = event.pos
            
        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                end_pos = event.pos
                # 1. Рисование прямоугольника на холсте
                if draw_mode == 'rect':
                    width = end_pos[0] - start_pos[0]
                    height = end_pos[1] - start_pos[1]
                    pygame.draw.rect(canvas, current_color, (start_pos[0], start_pos[1], width, height), 2)
                
                # 2. Рисование круга на холсте
                elif draw_mode == 'circle':
                    radius = int(((end_pos[0] - start_pos[0])**2 + (end_pos[1] - start_pos[1])**2)**0.5)
                    pygame.draw.circle(canvas, current_color, start_pos, radius, 2)
                
                drawing = False
                start_pos = None

        if event.type == pygame.MOUSEMOTION:
            if drawing:
                # Обычный карандаш
                if draw_mode == 'pencil':
                    pygame.draw.circle(canvas, current_color, event.pos, 3)
                # 3. Ластик (рисуем белым цветом)
                elif draw_mode == 'eraser':
                    pygame.draw.circle(canvas, WHITE, event.pos, 20)

    # Визуализация "предпросмотра" фигуры пока тянем мышку
    if drawing and start_pos:
        curr_pos = pygame.mouse.get_pos()
        if draw_mode == 'rect':
            pygame.draw.rect(screen, current_color, (start_pos[0], start_pos[1], curr_pos[0]-start_pos[0], curr_pos[1]-start_pos[1]), 2)
        elif draw_mode == 'circle':
            radius = int(((curr_pos[0] - start_pos[0])**2 + (curr_pos[1] - start_pos[1])**2)**0.5)
            pygame.draw.circle(screen, current_color, start_pos, radius, 2)

    draw_menu()
    pygame.display.flip()

pygame.quit()