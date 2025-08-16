import customtkinter as ctk
from Windowscapture import *
import cv2 as cv
from Myclassbot import *
from time import time
from Classclick import *
import threading

# ตั้งค่า customtkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class FlyXBotGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("FlyX Bot Controller")
        self.root.geometry("450x500")
        self.root.resizable(False, False)
        
        # ตัวแปรสำหรับควบคุมบอท
        self.bot_running = False
        self.bot_thread = None
        self.windowname = 'FlyX - Google Chrome'
        self.windows = None
        self.myclick = None
        self.hwid = None
        self.rectangle = (502, 775, 930, 935)
        
        self.setup_ui()
        
    def setup_ui(self):
        # หัวเรื่อง
        title_label = ctk.CTkLabel(
            self.root, 
            text="🚀 FlyX Bot Controller", 
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=30)
        
        # แผง Status
        status_frame = ctk.CTkFrame(self.root)
        status_frame.pack(pady=20, padx=30, fill="x")
        
        self.status_label = ctk.CTkLabel(
            status_frame, 
            text="Status: ⏸️ Stopped",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.status_label.pack(pady=15)
        
        # แผง Control
        control_frame = ctk.CTkFrame(self.root)
        control_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        control_title = ctk.CTkLabel(
            control_frame, 
            text="Bot Controls",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        control_title.pack(pady=20)
        
        # ปุ่ม Start Bot
        self.start_button = ctk.CTkButton(
            control_frame,
            text="🎮 Start Bot",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            width=200,
            command=self.start_bot,
            fg_color=("#23a51f", "#23a51f"),
            hover_color=("#147019", "#147019")
        )
        self.start_button.pack(pady=15)
        
        # ปุ่ม Stop Bot
        self.stop_button = ctk.CTkButton(
            control_frame,
            text="⏹️ Stop Bot",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            width=200,
            command=self.stop_bot,
            fg_color=("#c42b1c", "#a23522"),
            hover_color=("#a23522", "#8b2914"),
            state="disabled"
        )
        self.stop_button.pack(pady=15)
    
    def log_message(self, message):
        """บันทึกข้อความลงใน console"""
        print(message)
    
    def start_bot(self):
        """เริ่มการทำงานของบอท"""
        if not self.bot_running:
            try:
                # ตั้งค่าการเชื่อมต่อ
                self.windows = WindowCapture(self.windowname)
                self.myclick = Click(self.windowname)
                self.hwid = self.myclick.getchromeid()
                
                self.bot_running = True
                self.bot_thread = threading.Thread(target=self.bot_loop, daemon=True)
                self.bot_thread.start()
                
                # อัพเดท UI
                self.start_button.configure(state="disabled")
                self.stop_button.configure(state="normal")
                self.status_label.configure(text="Status: 🚀 Bot Running")
                self.log_message("Bot started successfully!")
                
            except Exception as e:
                self.log_message(f"❌ Failed to start bot: {str(e)}")
                self.status_label.configure(text="Status: ❌ Start Failed")
    
    def stop_bot(self):
        """หยุดการทำงานของบอท"""
        self.bot_running = False
        
        # อัพเดท UI
        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")
        self.status_label.configure(text="Status: ⏸️ Stopped")
        self.log_message("Bot stopped!")
    
    def bot_loop(self):
        windowname = 'FlyX - Google Chrome'
        windows = WindowCapture(windowname)
        myclick = Click(windowname)
        hwid = myclick.getchromeid()
        rectangle = (502, 775, 930, 935)

        while self.bot_running:
            # Find start button
            sceen = windows.screenshot()
            point = Classbot(sceen, "img/start.png").searchArea(debug=False, rectangle=rectangle)
            if point[0]:
                x, y = point[1][0]
                myclick.control_click(hwid, x, y)

            # Check cashout by pixel color
            sceen = windows.screenshot()
            search = Classbot(sceen)
            point = search.getcolor(836, 858, "0x680A08")

            if point[0]:
                x, y = 836, 858
                while self.bot_running:
                    myclick.control_click(hwid, x, y)
                    sceen = windows.screenshot()
                    search = Classbot(sceen)
                    point = search.getcolor(836, 858, "0x680A08")
                    if not point[0]:
                        break

            if cv.waitKey(1) == ord('q'):
                break
            # Check cashout by pixel color
            sceen = windows.screenshot()
            search = Classbot(sceen)
            point = search.getcolor(836, 858, "0xDE5916")

            if point[0]:
                x, y = 836, 858
                while self.bot_running:
                    myclick.control_click(hwid, x, y)
                    sceen = windows.screenshot()
                    search = Classbot(sceen)
                    point = search.getcolor(836, 858, "0xDE5916")
                    if not point[0]:
                        break

            if cv.waitKey(1) == ord('q'):
                break
    
    def run(self):
        """รันแอพพลิเคชัน"""
        self.root.mainloop()

if __name__ == "__main__":
    app = FlyXBotGUI()
    app.run()