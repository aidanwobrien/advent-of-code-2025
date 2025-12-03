import pygame as pg
import math

class Dial:
    def __init__(self, screen, tick_cols, current_tick, radius, line_width, sequence_list, log_file):
        self.screen = screen
        self.width, self.height = self.screen.get_size()
    
        self.current_tick = current_tick
        self.sequence_list = sequence_list
        self.sequence_index = 0
        self.counter = 0

        self.tick_cols = tick_cols
        self.radius = radius   
        self.line_width = line_width

        self.log_file = log_file

        self.log(f"Length of Sequence List: {len(self.sequence_list)}")
        self.log(f"Starting Tick: {self.current_tick}")

    def log(self, message):
        with open(self.log_file, "a") as f:
            f.write(str(message) + "\n")

    def update(self):
        
        # if the index is greater than the list (ie done running through the list)
        if self.sequence_index >= len(self.sequence_list):
            # get the final counter count
            self.log(f"FINAL COUNT: {self.counter}")
            print("Complete!")
            print("FINAL COUNT:", self.counter)
            return False

        # otherwise keep running through the list
        else:
            
            # look at the current sequence index
            step = self.sequence_list[self.sequence_index]
            self.log(f"Moving {step} ticks")
            # the new tick will be the current_tick plus how many steps from the sequence, and wrapped by the tick_cols
            self.current_tick = (self.current_tick + step) % self.tick_cols
            # print which tick we're at now
            # self.log(f"Current Tick: {self.current_tick}")
            # print("Current Tick:", self.current_tick)

            # increase the sequence index
            self.sequence_index += 1
            # show which sequnce index we're at now
            self.log(f"Current Tick: {self.current_tick}...Sequence Index: {self.sequence_index} / {len(self.sequence_list)}")
            # print("Sequence Index: ", self.sequence_index, " / ",  len(self.sequence_list))

            # if the current tick ever lands on 0, increase the counter
            if self.current_tick == 0:
                self.counter += 1
                self.log(f"Counter increased... Count now at {self.counter}")
                # print("Counter increased...Count now at: ", self.counter)

            return True

    def draw(self):

        center_x = self.width / 2
        center_y = self.height / 2
        tick_length = 20

        # draw cirlce
        pg.draw.circle(self.screen, (0,0,0), (center_x, center_y), self.radius, width=self.line_width)

        # draw ticks
        for tick in range(0,self.tick_cols):
            angle = (tick / (self.tick_cols)) * 2 * math.pi
            
            x_outer = center_x + math.cos(angle) * (self.radius - tick_length)
            y_outer = center_y + math.sin(angle) * (self.radius - tick_length)

            x_inner = center_x + math.cos(angle) * (self.radius)
            y_inner = center_y + math.sin(angle) * (self.radius)

            pg.draw.line(self.screen, (0,0,0), (x_inner, y_inner), (x_outer, y_outer), 2)

            font = pg.font.Font(None, 14)
            text_surface = font.render(str(tick), True, (0, 0, 0))
            self.screen.blit(text_surface, (x_outer, y_outer))

        # draw red hand jumping tick to tick
        hand_angle = (self.current_tick / self.tick_cols) * 2 * math.pi
        x_hand = center_x + math.cos(hand_angle) * self.radius
        y_hand = center_y + math.sin(hand_angle) * self.radius
        pg.draw.line(self.screen, (255,0,0), (center_x, center_y), (x_hand, y_hand), 3)

