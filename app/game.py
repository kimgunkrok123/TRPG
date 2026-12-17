# No Ai Made By PiterKim (>.<)
# [|] MIT Lisence 

from pathlib import Path
import customtkinter as ctk 
import pygame

#--Scene Manager
class Scene : # Scene Bone
    """[UtilsLIB]Scene Class Bone class"""
    def __init__(self,screen,manager) :
        self.screen = screen
        self.manager = manager
    def handle_event(self,event) :
        pass
    def update(self,dt) :
        pass
    def draw(self) :
        pass

class Scene_manager : # Scene Manager
    """[UtilsLIB]Scene Manager class"""
    def __init__(self,screen):
        self.screen = screen
        self.current_scene = None
    def change_scene(self, scene_class) :
        self.current_scene = scene_class(self,self.screen)
    def handle_event(self,event) :
        if self.current_scene : self.current_scene.handle_event(event)
    def update(self,dt) :
        if self.current_scene : self.current_scene.update(dt)
    def draw(self) :
        if self.current_scene : self.current_scene.draw()
#--game
class Game :
    def __init__(self):
        pygame.init() #setting->
        pygame.display.set_caption("Test_vr0.0.1")
        #pygame.display.set_icon(pygame.image.load(self.extra_path("assets/icon.png")).convert_alpha())
        self.Screen = pygame.display.set_mode((1600,900),pygame.RESIZABLE)# delet RESIZEABLE later...
        self.Clock = pygame.time.Clock()
        self.GameRun = True
        self.fps = 60

        #Set Font
        self.font_Nanum = pygame.Font(self.extra_path("assets/ttf/NanumBarunGothic-YetHangul.ttf"),20)
        self.font_Orbit = pygame.Font(self.extra_path("assets/ttf/Orbit-Regular.ttf"),20)

        #Debug ingame text 
        #self.debug_txt = self.font_Nanum.render("txt",True,color="black")

        while self.GameRun :
            pygame.display.flip()
            self.Clock.tick(self.fps)
            self.Screen.fill((255,255,255))

            for event in pygame.event.get() :
                if event.type == pygame.QUIT :
                    self.GameRun = False

            #--Debug text render
            #self.Screen.blit(self.render_debug_txt)

    def extra_path(self, path : str) :
        BaseDir = Path(__file__).resolve().parent.parent
        return BaseDir / path

if __name__ == "__main__" :
    print("testing...")
    game = Game()
