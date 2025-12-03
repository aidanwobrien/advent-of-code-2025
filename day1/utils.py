import pygame as pg
import os

def draw_text(screen, text, size, colour, pos):

    font = pg.font.SysFont(None, size)
    text_surface = font.render(text, True, colour)
    text_rect = text_surface.get_rect(topleft = pos)

    screen.blit(text_surface, text_rect)



def check_log_file():

    file_path = "day1/answer.txt"

    # Check if the file exists, then delete it
    if os.path.exists(file_path):
        os.remove(file_path)
        print(f"{file_path} has been deleted.")
    else:
        print(f"{file_path} does not exist.")

