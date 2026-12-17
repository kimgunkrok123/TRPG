# Game Lancher
try:
    import os
    import requests
    import customtkinter as ctk
    import subprocess as subps
    from time import localtime, sleep
    from pathlib import Path
    from sys import platform
except ImportError as error :
    raise print(f"{error} is missing")

class App(ctk.CTk) :
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.version = "0.0.1-Alpha"
        self.title("TRPG luncher")
        self.geometry("900x600")
        self.resizable(width=False,height=False)

        #find computer
        self.get_logs = []
        self.os_name = platform
        self.os_file_ex = ""
        self.gamefile_name = "game"
        self.gameDIR_path = self.extra_path("../game")
        if self.os_name == "linux" :
            self.os_file_ex = ""
        elif self.os_name == "win32" :
            self.os_file_ex = ".exe"

        #color list
        self.c_list = {"bg":"#13151a","card":"#1b1e25","pressed_btn":"#c5c9d3",
        "border_line":"#2a2e38","txt":"#eceef2","s_txt":"#8b91a0"}

        #load fonts
        ctk.FontManager.load_font(self.extra_path("./assets/ttf/GowunBatang-Regular.ttf")) #GowunBatang
        ctk.FontManager.load_font(self.extra_path("./assets/ttf/Orbit-Regular.ttf")) #Orbit
        ctk.FontManager.load_font(self.extra_path("./assets/ttf/YetHangul.ttf")) #YetHangul

        #-Make Main Form
        self.main_frame = ctk.CTkFrame(master=self,width=900,height=600,fg_color=self.c_list["bg"])# make main frame
        self.main_frame.pack(side="top")# pack frame
        self.main_frame.pack_propagate(False)# False Size change
        self.main_font = "GowunBatang"

        #-Main content
        self.main_title_text = ctk.CTkLabel(
            master=self.main_frame,text="TRPG-Alpha",font=(self.main_font,70),
            fg_color=self.c_list["bg"],text_color=self.c_list["txt"],width=100,height=100)
        self.main_title_text.pack(side="top")

        self.main_start_btn = ctk.CTkButton(
            master=self.main_frame,text="Play",font=(self.main_font,20),width=200,command=self.input_play,
            bg_color=self.c_list["bg"],fg_color=self.c_list["txt"],text_color=self.c_list["bg"],hover_color=self.c_list["txt"])
        self.main_start_btn.pack(side="top")

        self.main_update_btn = ctk.CTkButton(
            master=self.main_frame,text="Check Update",font=(self.main_font,20),width=200,border_width=1,command=self.input_update,
            border_color=self.c_list["border_line"],bg_color=self.c_list["bg"],fg_color=self.c_list["bg"],
            text_color=self.c_list["txt"],hover_color=self.c_list["bg"])
        self.main_update_btn.pack(side="top")

        self.main_status = "Up to date"
        self.main_status_text = ctk.CTkLabel(
            master=self.main_frame,text=self.main_status,width=10,height=10,
            font=(self.main_font,15),fg_color=self.c_list["bg"],text_color=self.c_list["txt"])
        self.main_status_text.pack(side="top")

        self.main_version_text = ctk.CTkLabel(
            master=self.main_frame,text=f"Version {self.version}",width=10,height=10,
            font=(self.main_font,15),fg_color=self.c_list["bg"],text_color=self.c_list["s_txt"])
        self.main_version_text.pack(side="top")

        self.main_pbar = ctk.CTkProgressBar(
            master=self.main_frame,width=800,height=5,corner_radius=10,progress_color=self.c_list["txt"],
            mode="determinate",determinate_speed=0.1)
        self.main_pbar.pack(side="top")
        self.main_pbar.set(0)

    #playBTN -> test -> subprocess -> start Game
    def input_play(self) :
        #-change launcher ui 
        self.main_start_btn.configure(text="Launching",fg_color=self.c_list["pressed_btn"],hover_color=self.c_list["pressed_btn"])
        self.main_status_text.configure(text="Launching game")
        self.main_pbar.configure(mode="indeterminate",indeterminate_speed=0.5)
        self.main_pbar.start()
        #-test
        self.os_test = False
        if os.path.exists(self.gameDIR_path) : # find game path
            if os.path.exists(f"{self.gameDIR_path}/{self.gamefile_name}.{self.os_file_ex}") : # find game
                self.os_test = True #run
            else : 
                self.get_logs.append(f"Game file({self.gamefile_name}{self.os_file_ex}) dosn't exist")
                self.after(3000,self.exit_play)
        else : 
            self.get_logs.append(f"No folder on {self.gameDIR_path} Download Game")
            self.after(3000,self.exit_play)
        #-start subp 
        if self.os_test == True :
            self.subps_game_command = [f"{self.gameDIR_path}/{self.gamefile_name}{self.os_file_ex}"]
            self.game_process = subps.Popen(args=self.subps_game_command)# start game process
            self.after(3000,self.exit_play)
    def exit_play(self) :
        # fix ui again 
        self.main_start_btn.configure(text="Play",fg_color=self.c_list["txt"],hover_color=self.c_list["txt"])
        self.main_status_text.configure(text="Game is running")
        self.main_pbar.configure(mode="determinate",determinate_speed=0.5)
        self.main_pbar.stop()

    #updateBTN -> find git realese version&Match -> get realese -> unzip 
    def input_update(self) :  
        pass

    def extra_path(self, path : str) :
            BaseDir = Path(__file__).resolve().parent.parent
            return BaseDir / path
    
    def start(self) :
        self.mainloop()

if __name__ == "__main__" :
    app = App()
    app.start()