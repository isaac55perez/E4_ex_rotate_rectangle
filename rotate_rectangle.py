# Please install the required libraries before running this script:
# pip install pygame pygame_gui numpy

import pygame
import pygame_gui
import numpy as np

# Initialize Pygame
pygame.init()

# Screen dimensions
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Rotate and Scale Rectangle")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# Pygame GUI Manager
manager = pygame_gui.UIManager((width, height))

# UI Elements
angle_slider = pygame_gui.elements.UIHorizontalSlider(
    relative_rect=pygame.Rect((10, 10), (300, 20)),
    start_value=0,
    value_range=(0, 360),
    manager=manager
)
scale_slider = pygame_gui.elements.UIHorizontalSlider(
    relative_rect=pygame.Rect((10, 40), (300, 20)),
    start_value=1.0,
    value_range=(0.1, 2.0),
    manager=manager
)

# Rectangle corners (as a numpy array)
original_corners = np.array([
    [2, 6, 1],
    [-2, 6, 1],
    [-2, -6, 1],
    [2, -6, 1]
])

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    time_delta = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        manager.process_events(event)

    manager.update(time_delta)

    # Get values from sliders
    angle_degrees = angle_slider.get_current_value()
    scale_factor = scale_slider.get_current_value()

    # --- Transformations ---
    angle_radians = np.radians(angle_degrees)

    # Rotation matrix
    rotation_matrix = np.array([
        [np.cos(angle_radians), -np.sin(angle_radians), 0],
        [np.sin(angle_radians), np.cos(angle_radians), 0],
        [0, 0, 1]
    ])

    # Scaling matrix
    scaling_matrix = np.array([
        [scale_factor, 0, 0],
        [0, scale_factor, 0],
        [0, 0, 1]
    ])

    # Combined transformation matrix
    transform_matrix = np.dot(rotation_matrix, scaling_matrix)

    # Apply transformation
    transformed_corners = np.dot(original_corners, transform_matrix)

    # --- Drawing ---
    screen.fill(white)

    # Transform to screen coordinates
    scaled_and_transformed_corners = []
    for x, y, _ in transformed_corners:
        screen_x = x * 20 + width // 2
        screen_y = -y * 20 + height // 2
        scaled_and_transformed_corners.append((screen_x, screen_y))

    # Draw the rectangle lines
    pygame.draw.polygon(screen, black, scaled_and_transformed_corners, 2)

    # Draw the corner points
    for corner in scaled_and_transformed_corners:
        pygame.draw.circle(screen, red, corner, 5)

    # Draw UI
    manager.draw_ui(screen)

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()