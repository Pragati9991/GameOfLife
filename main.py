import time
import pygame
import numpy as np
import random
import math
import json
import os

# Colors
COLOR_BG = (10, 10, 10)
COLOR_GRID = (30, 30, 60)
COLOR_DIE_NEXT = (180, 150, 200)
COLOR_ALIVE_NEXT = (255, 105, 180)
WHITE = (255, 255, 255)
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER_COLOR = COLOR_ALIVE_NEXT

# Global variable to store all generations
all_generations = []

# Twin Bee pattern function
def add_twin_bee(cells, start_row, start_col):
    twin_bee_positions = [
        (start_row, start_col + 1), (start_row, start_col + 2), (start_row + 1, start_col),
        (start_row + 1, start_col + 3), (start_row + 2, start_col + 1), (start_row + 2, start_col + 2),
        (start_row, start_col + 5), (start_row, start_col + 6), (start_row + 1, start_col + 4),
        (start_row + 1, start_col + 7), (start_row + 2, start_col + 5), (start_row + 2, start_col + 6)
    ]
    for (r, c) in twin_bee_positions:
        cells[r, c] = 1

# Save all generations to a JSON file
def save_all_generations():
    """
    Save all generations to a JSON file in compact horizontal array format.
    """
    global all_generations
    data = {"generations": [[[int(cell) for cell in row] for row in grid] for grid in all_generations]}
    with open("all_generations.json", "w") as file:
        json.dump(data, file, indent=2, separators=(',', ':'))
    print("All generations saved to 'all_generations.json'.")

# Load all generations from a JSON file
def load_all_generations():
    """
    Load all generations from a JSON file. Returns the last saved generation.
    """
    global all_generations
    if os.path.exists("all_generations.json"):
        with open("all_generations.json", "r") as file:
            data = json.load(file)
        all_generations = [np.array(grid, dtype=int) for grid in data["generations"]]
        print("All generations loaded from 'all_generations.json'.")
        return all_generations[-1] if all_generations else None
    else:
        print("No saved game found.")
        return None

# Function for sparkle effects around alive cells
def add_sparkle(screen, x, y, color):
    sparkle_size = random.randint(1, 3)
    offset_x, offset_y = random.randint(-3, 3), random.randint(-3, 3)
    pygame.draw.circle(screen, color, (x + offset_x, y + offset_y), sparkle_size)

# Updating cell states with custom reproduction rule
def update(screen, cells, size, with_progress=False):
    updated_cells = np.zeros((cells.shape[0], cells.shape[1]))
    for row, col in np.ndindex(cells.shape):
        alive = np.sum(cells[row-1:row+2, col-1:col+2]) - cells[row, col]
        color = COLOR_BG if cells[row, col] == 0 else COLOR_ALIVE_NEXT

        if cells[row, col] == 1:
            if alive < 2:  # Underpopulation
                if with_progress:
                    color = COLOR_DIE_NEXT
            elif 2 <= alive <= 3:  # Lives
                updated_cells[row, col] = 1
                if with_progress:
                    color = COLOR_ALIVE_NEXT
            elif alive > 3:  # Overpopulation
                if with_progress:
                    color = COLOR_DIE_NEXT
        else:
            if alive == 3 or alive == 4:  # Reproduction
                updated_cells[row, col] = 1
                if with_progress:
                    color = COLOR_ALIVE_NEXT

        pygame.draw.rect(screen, color, (col * size, row * size, size - 1, size - 1))

        if updated_cells[row, col] == 1:
            add_sparkle(screen, col * size + size // 2, row * size + size // 2, WHITE)

    return updated_cells

# Menu interface 
def display_menu(screen, font):
    screen.fill(COLOR_BG)
    
    # Main title
    title_font = pygame.font.Font(None, 80)
    glow_intensity = abs(math.sin(pygame.time.get_ticks() * 0.005))
    glow_color = (int(255 * glow_intensity), int(105 * glow_intensity), int(180 * glow_intensity))
    title_text = title_font.render("GAME OF LIFE", True, glow_color)
    
    # Shadow effect on title
    shadow_offset = 5
    shadow_color = (150, 150, 150)
    shadow_text = title_font.render("GAME OF LIFE", True, shadow_color)
    
    title_x = (screen.get_width() - title_text.get_width()) // 2
    title_y = 80
    screen.blit(shadow_text, (title_x + shadow_offset, title_y + shadow_offset))
    screen.blit(title_text, (title_x, title_y))

    # Subtitle
    subtitle_font = pygame.font.Font(None, 50)
    subtitle_text = subtitle_font.render("Choose a Pattern", True, WHITE)
    subtitle_x = (screen.get_width() - subtitle_text.get_width()) // 2
    screen.blit(subtitle_text, (subtitle_x, 150))

    # Buttons
    button_texts = [" Random", "Twin Bee", " Exit"]
    buttons = []
    y_pos = 250
    mouse_pos = pygame.mouse.get_pos()

    for text in button_texts:
        text_rendered = font.render(text, True, WHITE)
        rect = pygame.Rect(300, y_pos, 200, 50) if text != " Exit" else pygame.Rect(325, y_pos, 150, 50)
        button_color = BUTTON_HOVER_COLOR if rect.collidepoint(mouse_pos) else BUTTON_COLOR
        pygame.draw.rect(screen, button_color, rect)
        screen.blit(text_rendered, (rect.x + (rect.width - text_rendered.get_width()) // 2, rect.y + 10))
        buttons.append((rect, text))
        y_pos += 70

    pygame.display.flip()
    return buttons

# Main game function
def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("GAME OF LIFE")
    font = pygame.font.Font(None, 40)
    instruction_font = pygame.font.Font(None, 30)

    pattern_choice = None
    running = False
    show_instructions = True

    global all_generations
    all_generations = []

    # Display menu and capture choice
    while pattern_choice is None:
        buttons = display_menu(screen, font)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for rect, text in buttons:
                    if rect.collidepoint(event.pos):
                        if text == " Random":
                            pattern_choice = "random"
                        elif text == "Twin Bee":
                            pattern_choice = "twin_bee"
                        elif text == " Exit":
                            pygame.quit()
                            return

    rows, cols = 60, 80
    cells = np.zeros((rows, cols))
    if pattern_choice == "random":
        for row in range(rows):
            for col in range(cols):
                if random.random() < 0.15:
                    cells[row, col] = 1
    elif pattern_choice == "twin_bee":
        add_twin_bee(cells, rows // 2 - 1, cols // 2 - 4)

    screen.fill(COLOR_GRID)
    update(screen, cells, 10)
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running
                    if running:
                        show_instructions = False
                elif event.key == pygame.K_s:
                    all_generations.append(cells.copy())
                    save_all_generations()
                elif event.key == pygame.K_l:
                    loaded_cells = load_all_generations()
                    if loaded_cells is not None:
                        cells = loaded_cells

        if running:
            screen.fill(COLOR_GRID)
            cells = update(screen, cells, 10, with_progress=True)

        if show_instructions:
            popup_width, popup_height = 700, 85
            popup_rect = pygame.Surface((popup_width, popup_height))
            popup_rect.set_alpha(180)
            popup_rect.fill((100, 149, 237))
            popup_x = (screen.get_width() - popup_width) // 2
            popup_y = (screen.get_height() - popup_height) // 2
            screen.blit(popup_rect, (popup_x, popup_y))
            instruction_text = instruction_font.render("Press SPACE to Play/Pause : S to save/ L to load a saved game", True, WHITE)
            text_x = popup_x + (popup_width - instruction_text.get_width()) // 2
            text_y = popup_y + (popup_height - instruction_text.get_height()) // 2
            screen.blit(instruction_text, (text_x, text_y))

        pygame.display.update()
        time.sleep(0.1)

if __name__ == "__main__":
    main()
