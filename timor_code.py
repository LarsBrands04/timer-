import tkinter as tk

class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro Timer")
        self.root.geometry("320x360")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.work_seconds = 25 * 60
        self.break_seconds = 5 * 60
        self.remaining = self.work_seconds
        self.is_running = False
        self.is_work_session = True
        self.timer_id = None

        # Session status label
        self.status_label = tk.Label(
            self.root,
            text="FOCUS SESSION",
            font=("Segoe UI", 14, "bold"),
            bg="#1e1e1e",
            fg="#ff9f0a"
        )
        self.status_label.pack(pady=(30, 10))

        # Countdown display
        self.time_label = tk.Label(
            self.root,
            text=self.format_time(self.remaining),
            font=("Segoe UI", 48, "bold"),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        self.time_label.pack(pady=15)

        # Control buttons
        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(pady=25)

        self.start_btn = tk.Button(
            btn_frame,
            text="Start",
            font=("Segoe UI", 12, "bold"),
            bg="#30d158",
            fg="#000000",
            width=8,
            bd=0,
            pady=8,
            command=self.start_timer
        )
        self.start_btn.grid(row=0, column=0, padx=6)

        self.pause_btn = tk.Button(
            btn_frame,
            text="Pause",
            font=("Segoe UI", 12, "bold"),
            bg="#ff9f0a",
            fg="#000000",
            width=8,
            bd=0,
            pady=8,
            command=self.pause_timer
        )
        self.pause_btn.grid(row=0, column=1, padx=6)

        self.reset_btn = tk.Button(
            btn_frame,
            text="Reset",
            font=("Segoe UI", 12, "bold"),
            bg="#3a3a3c",
            fg="#ffffff",
            width=8,
            bd=0,
            pady=8,
            command=self.reset_timer
        )
        self.reset_btn.grid(row=0, column=2, padx=6)

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        return f"{mins:02d}:{secs:02d}"

    def start_timer(self):
        if not self.is_running:
            self.is_running = True
            self.countdown()

    def pause_timer(self):
        if self.is_running:
            self.is_running = False
            if self.timer_id:
                self.root.after_cancel(self.timer_id)

    def reset_timer(self):
        self.pause_timer()
        self.is_work_session = True
        self.remaining = self.work_seconds
        self.status_label.config(text="FOCUS SESSION", fg="#ff9f0a")
        self.time_label.config(text=self.format_time(self.remaining))

    def countdown(self):
        if self.is_running:
            if self.remaining > 0:
                self.time_label.config(text=self.format_time(self.remaining))
                self.remaining -= 1
                self.timer_id = self.root.after(1000, self.countdown)
            else:
                self.switch_session()

    def switch_session(self):
        self.is_work_session = not self.is_work_session
        if self.is_work_session:
            self.remaining = self.work_seconds
            self.status_label.config(text="FOCUS SESSION", fg="#ff9f0a")
        else:
            self.remaining = self.break_seconds
            self.status_label.config(text="BREAK TIME", fg="#30d158")
        self.countdown()

if __name__ == "__main__":
    root = tk.Tk()
    PomodoroTimer(root)
    root.mainloop()