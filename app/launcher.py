# Game Lancher
try:
    import os
    import sys
    import requests
    import zipfile
    import shutil
    import customtkinter as ctk
    import subprocess as subps
    from pathlib import Path
    from sys import platform
except ImportError as error :
    raise ImportError(f"{error} is missing") from error

class App(ctk.CTk) :
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        with open(self.extra_path("./version.txt"),"r") as f :
            self.version = f.read()
        self.launcher_name = os.path.basename(__file__)
        self.current_dir = Path(__file__).resolve().parent

        self.title("TRPG luncher")
        self.geometry("900x600")
        self.resizable(width=False,height=False)

        #find computer
        self.github_api_key = ""
        self.github_id = ""
        self.get_logs = []
        self.os_name = platform
        self.os_file_ex = ""
        self.gamefile_name = "game"
        self.gameDIR_path = self.extra_path("./game")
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
        #-change launcher ui
        self.main_status_text.configure(text="Checking for update")
        self.after(1000,self.find_update)
    def find_update(self) :
        #-find github release version and match 
        self.github_repo_status = "private"
        self.GITHUB_REPO = "kimgunkrok123/TRPG"
        self.API_SERVER_URL = f"https://api.github.com/repos/{self.GITHUB_REPO}"

        #-request public repo
        self.github_response = requests.get(f"{self.API_SERVER_URL}/releases/latest",timeout=15)
        #-request private repo
        #self.github_response = requests.get(f"{self.API_SERVER_URL}/releases/latest",auth=(self.github_id,self.github_api_key),timeout=15)
        self.github_response.raise_for_status()

        self.github_recive = self.github_response.json() # github recive data
        if self.github_recive["tag_name"] != self.version :
            self.after(1000,self.get_update)
        else :
            self.exit_update(mode="no_update")
    def get_update(self) :
        #-download github latest version
        if self.os_name == "win32" : # find os 
            target_os = "window"
        elif self.os_name == "linux" :
            target_os = "linux"
        else :
            raise OSError("Unsupported OS")
        
        #find os zip asset
        assets = self.github_recive.get("assets",[])
        self.zip_assets = next(
            (
                asset for asset in assets 
                if asset["name"] == f"{target_os}.zip"
            ),None
        )
        if self.zip_assets is None :
            raise FileNotFoundError(f"{target_os}.zip is not found")

        # download find os asset
        self.download_url = self.zip_assets["url"]
        self.download_response = requests.get(
            self.download_url,
            headers={'Accept': 'application/octet-stream'}, 
            stream=True,timeout=15)
        self.download_response.raise_for_status()
        if self.download_response.status_code == 200 :
            self.update_file = self.current_dir / "new_update.zip"
            with open(self.update_file,"wb") as update :
                for chunk in self.download_response.iter_content(chunk_size=1024*1024) :
                    if chunk :
                        update.write(chunk)

        #-unzip download 
        self.update_temp_dir = self.current_dir / "update_temp_dir"
        with zipfile.ZipFile(self.update_file,"r") as zip_ref : # extract zip safely
            base = self.update_temp_dir.resolve()
            for info in zip_ref.infolist() :
                target = (base/info.filename).resolve()
                if not target.is_relative_to(base) :
                    raise ValueError("Unsafe ZIP path")
            zip_ref.extractall(base)

        #-Update file on current dir
        shutil.copytree(
            self.update_temp_dir,
            self.current_dir,
            dirs_exist_ok= True
        )

        #-rmove temp dir and update file
        os.remove(self.update_file)
        shutil.rmtree(self.update_temp_dir)

        #-change version file
        with open(self.extra_path("version.txt"),"w") as f :
            f.write(self.github_recive["tag_name"])

        #-restart
        self.after(1000,self.restart_update)
    def restart_update(self) :
        if getattr(sys,"frozen", False) :
            #exe/linux app
            executable = sys.executable
            args = [executable]
            working_dir = Path(sys.executable).resolve().parent
        else :
            # python app
            executable = sys.executable
            args = [executable,str(Path(__file__).resolve())]
            working_dir = Path(__file__).resolve().parent
        subps.Popen(
            args,
            cwd=working_dir,
            start_new_session=True
        )
        self.destroy()
    def exit_update(self,mode = "complete",mod_txt="Up to date") :
        if mode == "complete" :
            mod_txt = "Up to date"
        if mode == "no_update" :
            mod_txt = "No Update left"
        if mode == "no_api" :
            mod_txt = "Need Api key"
        self.main_status_text.configure(text=mod_txt)

    def extra_path(self, path : str) :
            return Path(__file__).resolve().parent.parent / path
    
    def start(self) :
        self.mainloop()

if __name__ == "__main__" :
    app = App()
    app.start()