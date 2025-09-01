import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
import pygame
import json
import os
from datetime import datetime, date

class FocusTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("专注时间管理器")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # 初始化pygame音频
        pygame.mixer.init()
        
        # 应用状态变量
        self.is_running = False
        self.is_paused = False
        self.remaining_time = 0
        self.total_focus_time = 0
        self.start_time = None
        self.music_playing = False
        
        # 加载今日专注时间
        self.load_today_focus_time()
        
        # 创建UI
        self.create_widgets()
        
        # 启动时间更新线程
        self.update_thread = threading.Thread(target=self.update_timer, daemon=True)
        self.update_thread.start()
    
    def create_widgets(self):
        # 主标题
        title_label = tk.Label(self.root, text="专注时间管理器", font=("Arial", 18, "bold"))
        title_label.pack(pady=20)
        
        # 时间设置框架
        time_frame = ttk.LabelFrame(self.root, text="设置专注时间", padding=20)
        time_frame.pack(fill="x", padx=20, pady=10)
        
        # 小时设置
        hours_frame = tk.Frame(time_frame)
        hours_frame.pack(fill="x", pady=5)
        tk.Label(hours_frame, text="小时:").pack(side="left")
        self.hours_var = tk.StringVar(value="0")
        hours_spinbox = ttk.Spinbox(hours_frame, from_=0, to=23, width=10, textvariable=self.hours_var)
        hours_spinbox.pack(side="right")
        
        # 分钟设置
        minutes_frame = tk.Frame(time_frame)
        minutes_frame.pack(fill="x", pady=5)
        tk.Label(minutes_frame, text="分钟:").pack(side="left")
        self.minutes_var = tk.StringVar(value="25")
        minutes_spinbox = ttk.Spinbox(minutes_frame, from_=0, to=59, width=10, textvariable=self.minutes_var)
        minutes_spinbox.pack(side="right")
        
        # 倒计时显示
        self.timer_label = tk.Label(self.root, text="25:00", font=("Arial", 48, "bold"))
        self.timer_label.pack(pady=20)
        
        # 控制按钮框架
        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=20)
        
        # 开始/暂停按钮
        self.start_button = ttk.Button(control_frame, text="开始专注", command=self.start_timer, width=15)
        self.start_button.pack(side="left", padx=5)
        
        # 重置按钮
        self.reset_button = ttk.Button(control_frame, text="重置", command=self.reset_timer, width=15)
        self.reset_button.pack(side="left", padx=5)
        
        # 音乐控制按钮
        music_frame = tk.Frame(self.root)
        music_frame.pack(pady=10)
        
        self.music_button = ttk.Button(music_frame, text="播放背景音乐", command=self.toggle_music, width=20)
        self.music_button.pack()
        
        # 今日专注时间显示
        stats_frame = ttk.LabelFrame(self.root, text="今日统计", padding=15)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        self.stats_label = tk.Label(stats_frame, text=f"今日专注时间: {self.format_time(self.total_focus_time)}", 
                                   font=("Arial", 12))
        self.stats_label.pack()
        
        # 更新显示
        self.update_display()
    
    def start_timer(self):
        if not self.is_running:
            # 开始计时
            hours = int(self.hours_var.get())
            minutes = int(self.minutes_var.get())
            self.remaining_time = hours * 3600 + minutes * 60
            
            if self.remaining_time <= 0:
                messagebox.showwarning("警告", "请设置有效的专注时间！")
                return
            
            self.is_running = True
            self.is_paused = False
            self.start_time = time.time()
            self.start_button.config(text="暂停")
            
            # 自动开始播放音乐
            if not self.music_playing:
                self.toggle_music()
        else:
            # 暂停/继续
            if self.is_paused:
                self.is_paused = False
                self.start_time = time.time() - (self.remaining_time - self.remaining_time)
                self.start_button.config(text="暂停")
            else:
                self.is_paused = True
                self.start_button.config(text="继续")
    
    def reset_timer(self):
        self.is_running = False
        self.is_paused = False
        hours = int(self.hours_var.get())
        minutes = int(self.minutes_var.get())
        self.remaining_time = hours * 3600 + minutes * 60
        self.start_button.config(text="开始专注")
        self.update_display()
    
    def toggle_music(self):
        if not self.music_playing:
            try:
                music_file = "Deep Sleep Music - Waterfall.mp3"
                if os.path.exists(music_file):
                    pygame.mixer.music.load(music_file)
                    pygame.mixer.music.play(-1)  # 循环播放
                    self.music_playing = True
                    self.music_button.config(text="停止背景音乐")
                else:
                    messagebox.showerror("错误", f"找不到音乐文件: {music_file}")
            except Exception as e:
                messagebox.showerror("错误", f"播放音乐时出错: {str(e)}")
        else:
            pygame.mixer.music.stop()
            self.music_playing = False
            self.music_button.config(text="播放背景音乐")
    
    def update_timer(self):
        while True:
            if self.is_running and not self.is_paused:
                if self.remaining_time > 0:
                    self.remaining_time -= 1
                    
                    # 记录专注时间
                    if self.start_time:
                        elapsed = time.time() - self.start_time
                        self.total_focus_time += 1
                        self.start_time = time.time()
                else:
                    # 时间到
                    self.is_running = False
                    self.start_button.config(text="开始专注")
                    self.save_today_focus_time()
                    
                    # 停止音乐
                    if self.music_playing:
                        self.toggle_music()
                    
                    # 显示完成消息
                    self.root.after(0, lambda: messagebox.showinfo("完成", "专注时间结束！"))
            
            time.sleep(1)
    
    def update_display(self):
        if self.is_running or self.remaining_time > 0:
            self.timer_label.config(text=self.format_time(self.remaining_time))
        else:
            hours = int(self.hours_var.get())
            minutes = int(self.minutes_var.get())
            total_seconds = hours * 3600 + minutes * 60
            self.timer_label.config(text=self.format_time(total_seconds))
        
        self.stats_label.config(text=f"今日专注时间: {self.format_time(self.total_focus_time)}")
        
        # 每秒更新一次
        self.root.after(1000, self.update_display)
    
    def format_time(self, seconds):
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes:02d}:{secs:02d}"
    
    def load_today_focus_time(self):
        try:
            if os.path.exists("focus_stats.json"):
                with open("focus_stats.json", "r") as f:
                    data = json.load(f)
                    today = date.today().isoformat()
                    self.total_focus_time = data.get(today, 0)
        except Exception as e:
            print(f"加载统计数据时出错: {e}")
            self.total_focus_time = 0
    
    def save_today_focus_time(self):
        try:
            data = {}
            if os.path.exists("focus_stats.json"):
                with open("focus_stats.json", "r") as f:
                    data = json.load(f)
            
            today = date.today().isoformat()
            data[today] = self.total_focus_time
            
            with open("focus_stats.json", "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"保存统计数据时出错: {e}")

def main():
    root = tk.Tk()
    app = FocusTimerApp(root)
    
    # 设置窗口关闭事件
    def on_closing():
        if app.music_playing:
            pygame.mixer.music.stop()
        app.save_today_focus_time()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
