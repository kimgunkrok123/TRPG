import pygame
import random
import customtkinter as ctk
from threading import Thread
from time import sleep, time

class TRPG :
    def __init__(self):
        self.running = True
    def game(self):
        pygame.init()
        self.clock = pygame.time.Clock()        
        self.screen = pygame.display.set_mode((1200, 750))
        pygame.display.set_caption("TRPG")

        # function

        while self.running:
            self.screen.fill((0, 0, 0))
            self.clock.tick(60)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
    def panel(self):
        self.root = ctk.CTk()

        self.root.title("TRPG Panel")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        self.root.mainloop()

if __name__ == "__main__":
    app = TRPG()
    game_thread = Thread(target=app.game)
    panel_thread = Thread(target=app.panel)
    game_thread.start()
    panel_thread.start()