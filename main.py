import pygame
import sys
from pygame.locals import *
from PIL import Image
import tkinter as tk
from tkinter import filedialog

# 初始化pygame
pygame.init()

# 设置窗口
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Poem ASCII Art Generator')


font = pygame.font.SysFont('consolas', 12)
input_box = pygame.Rect(50, 50, 700, 32)
color_inactive = pygame.Color('lightskyblue3')
color_active = pygame.Color('dodgerblue2')
color = color_inactive
active = False
text = ''
image_path = None
ascii_art = []

# Open file dialog to select image
def select_image():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(filetypes=[('Image Files', '*.png;*.jpg;*.jpeg;*.bmp')])
    return file_path

# Generate ASCII art
def generate_ascii_art(image_path, poem):
    img = Image.open(image_path).convert('L')
    img = img.resize((80, 60))
    pixels = img.getdata()
    chars = [c for c in poem if c.isalpha()]
    if not chars:
        chars = ['.']
    ascii_chars = []
    idx = 0
    for i in range(60):
        line = ''
        for j in range(80):
            pixel = pixels[i * 80 + j]
            char = chars[idx % len(chars)]
            idx += 1
            if pixel < 128:
                line += char
            else:
                line += ' '
        ascii_chars.append(line)
    return ascii_chars

running = True
while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == MOUSEBUTTONDOWN:
            if input_box.collidepoint(event.pos):
                active = True
                color = color_active
            else:
                active = False
                color = color_inactive
        if event.type == KEYDOWN:
            if active:
                if event.key == K_RETURN:
                    pass
                elif event.key == K_BACKSPACE:
                    text = text[:-1]
                else:
                    text += event.unicode
            if event.key == K_i:
                image_path = select_image()
            if event.key == K_g and image_path and text:
                ascii_art = generate_ascii_art(image_path, text)

    screen.fill((30, 30, 30))
    # Input box
    pygame.draw.rect(screen, color, input_box, 2)
    txt_surface = font.render(text, True, (255, 255, 255))
    screen.blit(txt_surface, (input_box.x+5, input_box.y+5))
    # Tips
    tip1 = font.render('Type your poem, press i to select image, press g to generate ASCII art', True, (200, 200, 200))
    screen.blit(tip1, (50, 100))
    # Show ASCII art
    y_offset = 150
    for line in ascii_art:
        art_surface = font.render(line, True, (255, 255, 255))
        screen.blit(art_surface, (50, y_offset))
        y_offset += 12
    pygame.display.flip()
