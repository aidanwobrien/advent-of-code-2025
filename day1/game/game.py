import pygame as pg
import sys
from utils import draw_text
from game.dial import Dial
from sequence import final_sequence_list


class Game:
    def __init__(self, screen):
        self.screen = screen

        self.start_time = pg.time.get_ticks()
        self.width, self.height = self.screen.get_size()
        self.clock = pg.time.Clock()
        self.playing=False

        self.dial = Dial(screen, 
                         100,                   # number of ticks
                         50,                    # current tick to start at
                         400,                   # circle radius in px
                         2,                     # circle line width
                         final_sequence_list,   # sequence list from utils
                        "day1/answer.txt"       # path to the answer / logs
                         )     

    def run(self):
        self.playing = True
        while self.playing:
            self.clock.tick(60)
            events = pg.event.get()
            self.events(events)
            self.update(events)
            self.draw()

    def events(self, events):
        for event in events:

            # quit program
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            # quit with esc key
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    sys.exit()

    def update(self, events):

        if not self.playing:
            return

        playing = self.dial.update()

        # If the dial says we're done, stop the loop
        if not playing:
            self.playing = False

    def draw(self):
        self.screen.fill((255,255,255))
        self.dial.draw()

        # draw FPS indicator after all other draw loops are run (to check performance)
        draw_text(self.screen,
                  'fps={}'.format(round(self.clock.get_fps())),
                  25,
                  (255,255,255),
                  (10, self.height * 0.95))

        pg.display.flip()