import pygame
import random
import customtkinter as ctk
from threading import Thread
from time import sleep, time
import json 

#TRPG PALETTE — Monochrome
#=========================

BG_DARK       = (10,  10,  10)
BG_PANEL      = (17,  17,  17)
BG_HOVER      = (24,  24,  24)

BORDER        = (46,  46,  46)
BORDER_ACTIVE = (102, 102, 102)

TEXT_TITLE    = (240, 240, 240)
TEXT_MAIN     = (192, 192, 192)
TEXT_SUB      = (136, 136, 136)
TEXT_DIM      = (68,  68,  68)

HP_HIGH  = (180, 180, 180)
HP_LOW   = (160, 90,  90)

class TRPG :
    def __init__(self):
        self.running = True
        #info list player_info[player index][info index][info type]
        with open("./data/data.json", "r") as f:
            self.player_info = json.load(f)["player"]
    def game(self):
        pygame.init()
        self.clock = pygame.time.Clock()        
        self.screen = pygame.display.set_mode((1200, 750))
        pygame.display.set_caption("TRPG")
        self.MyFont = pygame.font.SysFont("timesnewroman", 15)
        self.MSG_Font = pygame.font.SysFont("timesnewroman", 14)

        self.msg_list = []
        self.R6 = False
        self.R100 = False

        # local
        lay_map = pygame.Rect(0,0,1000,580)
        lay_sidebar = pygame.Rect(1000,0,200,750)
        lay_playerbar = pygame.Rect(0,580,1000,170)

        # function
        while self.running:
            #draw
            self.screen.fill(BG_HOVER)
            pygame.draw.rect(self.screen, BORDER, lay_map, 1)
            pygame.draw.rect(self.screen, BORDER, lay_sidebar, 1)
            pygame.draw.rect(self.screen, BORDER, lay_playerbar, 1)
            
            for i in range(5) :
                Pb_p(self.screen,
                      0 + i*200, 
                      self.player_info[i][2], # HP
                      self.player_info[i][3], # S1
                      self.player_info[i][4], # S2
                      self.player_info[i][5], # S3
                      self.player_info[i][6], # S4
                      self.player_info[i][7], # S5
                      self.MyFont,            # Font
                      f"{self.player_info[i][0]}", # Name
                      self.player_info[i][1],# Position
                      self.player_info[i][8] # Max HP                        
                      )
            #msg
            for i, msg in enumerate(self.msg_list[-42:]):
                msg_surf = self.MSG_Font.render(msg, True, TEXT_MAIN)
                self.screen.blit(msg_surf, (1010, 10 + i*17))

            #load image
            self.load_image_json("./data/image.json")

            #cloack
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

        # Message Input
        self.MSG_Entry = ctk.CTkEntry(self.root, width=200)
        self.MSG_btn = ctk.CTkButton(self.root, text="Add Message", command=self.add_message)

        self.MSG_Entry.grid(row=0, column=0, padx=10, pady=10)
        self.MSG_btn.grid(row=0, column=1, padx=10, pady=10)

        # Random 6-sided die
        self.player_options = ctk.CTkOptionMenu(self.root, values=[self.player_info[i][0] for i in range(5)], width=150)
        self.skill_options = ctk.CTkOptionMenu(self.root, values=["추리","관찰","공격","행운","직감"], width=150)
        self.R6_btn = ctk.CTkButton(self.root, text="Roll D6", command=lambda: self.random_6(self.player_options.get()))

        self.player_options.grid(row=1, column=0, padx=10, pady=10)
        self.skill_options.grid(row=1, column=1, padx=10, pady=10)
        self.R6_btn.grid(row=2, column=1, padx=10, pady=10)

        # Random 100-sided die
        self.skill_index = {
                "추리": 3,
                "관찰": 4,
                "공격": 5,
                "행운": 6,
                "직감": 7
            }
        self.player_index = {
                self.player_info[i][0]: i for i in range(5)
            }
        self.R100_btn = ctk.CTkButton(
            self.root,
            text="Roll D100",
            command=lambda: self.random_100(
                self.player_options.get(),
                self.skill_options.get(),
                self.player_info[self.player_index[self.player_options.get()]][self.skill_index[self.skill_options.get()]][1]
            )
        )
        self.R100_btn.grid(row=2, column=0, padx=10, pady=10)

        # hp update
        self.hp_entry = ctk.CTkEntry(self.root, width=150)
        self.hp_btn = ctk.CTkButton(self.root, text="Update HP", command=lambda: self.update_hp(self.player_options.get(), int(self.hp_entry.get())))
        self.hp_entry.grid(row=3, column=0, padx=10, pady=10)
        self.hp_btn.grid(row=3, column=1, padx=10, pady=10)

        # draw image
        self.image_id_entry = ctk.CTkEntry(self.root, width=150)
        self.image_btn = ctk.CTkButton(self.root, text="Draw Image", command=lambda: self.draw_image(int(self.image_id_entry.get())))
        self.image_id_entry.grid(row=4, column=0, padx=10, pady=10)
        self.image_btn.grid(row=4, column=1, padx=10, pady=10)

        self.root.mainloop()
    def add_message(self):
        msg = self.MSG_Entry.get()
        self.msg_list.append(msg)
        self.MSG_Entry.delete(0, "end")
    def random_6(self,name):
        self.R6 = random.randint(1, 6)
        if self.R6 == 6:
            self.msg_list.append(f"{name}공격 6/1 -> ({self.R6}) 크리티컬!")
        else :
            self.msg_list.append(f"{name}공격 6/1 -> ({self.R6}) ")
    def random_100(self,name,skill,R):
        self.R100 = random.randint(1, 100)
        if self.R100 == 1:
            self.msg_list.append(f"{name}이 {skill} → 1 대성공!")
            self.msg_list.append("무언가 잘못되었다...")
            self.msg_list.append("개발자의 영혼이 타오른다...")
        elif self.R100 == 100:
            self.msg_list.append(f"{name}이 {skill} -> 100 대실패!")
        elif self.R100 <= R:
            self.msg_list.append(f"{name}이 {skill} -> ({self.R100}) ≤ {R} 성공!")
        else:
            self.msg_list.append(f"{name}이 {skill} -> ({self.R100}) > {R} 실패!")
    def update_hp(self,name,change):
        index = self.player_index[name]
        self.player_info[index][2] += change
        self.msg_list.append(f"{name}의 HP가 {change}만큼 변경되었습니다. 현재 HP: {self.player_info[index][2]}")
        self.hp_up = True
    def load_image_json(self, path):
        with open(path, "r") as f:
            data = json.load(f)
        self.image_list = data["images"]
    def draw_image(self, image_id):
        image = pygame.image.load(self.image_list[image_id][1])
        self.screen.blit(image, (0, 0))
        
class Pb_p:
    def __init__(self, screen, x, hp, s1, s2, s3, s4, s5, Font, Name, position, max_hp):
        self.screen = screen
        self.hp = hp
        self.max_hp = max_hp
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3
        self.s4 = s4  
        self.s5 = s5 
        self.x = x

        pygame.draw.rect(self.screen, (200, 200, 200), (self.x, 580, 200, 170), 1)

        Px = 180 * (self.hp/self.max_hp)



        hp_bar = pygame.Rect(self.x+10, 610, Px, 20)
        pygame.draw.rect(self.screen, HP_HIGH, hp_bar)
        hp_bar_border = pygame.Rect(self.x+10, 610, 180, 20)
        pygame.draw.rect(self.screen, (200, 200, 200), hp_bar_border, 1)

        name = Font.render(Name, True, TEXT_TITLE)
        pos_surf = Font.render(f"『{position}』", True, TEXT_MAIN)
        self.screen.blit(pos_surf, (self.x+75, 585))     
        hp = Font.render(f"HP: {self.hp}", True, BORDER)

        s1 = Font.render(f"{self.s1[0]}: {self.s1[1]}", True, TEXT_SUB)
        s2 = Font.render(f"{self.s2[0]}: {self.s2[1]}", True, TEXT_SUB)
        s3 = Font.render(f"{self.s3[0]}: {self.s3[1]}", True, TEXT_SUB)
        s4 = Font.render(f"{self.s4[0]}: {self.s4[1]}", True, TEXT_SUB)
        s5 = Font.render(f"{self.s5[0]}: {self.s5[1]}", True, TEXT_SUB)

        self.screen.blit(name,(self.x+10,585))
        self.screen.blit(pos_surf, (self.x+75, 585)) 
        self.screen.blit(hp,(self.x+10,612))
        self.screen.blit(s1,(self.x+10,645))
        self.screen.blit(s2,(self.x+10,675))
        self.screen.blit(s3,(self.x+10,705))
        self.screen.blit(s4,(self.x+100,645))
        self.screen.blit(s5,(self.x+100,675))

if __name__ == "__main__":
    trpg = TRPG()
    Thread(target=trpg.panel, daemon=True).start()  # tkinter → 서브 스레드
    trpg.game()