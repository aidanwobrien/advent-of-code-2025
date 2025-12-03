import pygame as pg
from game.game import Game
from utils import check_log_file

def main():
    
    check_log_file()

    pg.init()
    screen = pg.display.set_mode((0,0), pg.FULLSCREEN)

    game = Game(screen)
    game.run()

if __name__ == "__main__":
    main()

    