import customtkinter as ctk
from threading import Thread
import subprocess
import sys
import os
import datetime
import psutil
from collections import deque
import re
  
ASSISTANT_SCRIPT = os.path.join(os.path.dirname(__file__), "app.py")

class SmartDeskUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("🧠 SmartDesk AI")
        self.geometry("1000x750")
        self.resizable(True, True)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        # Scale for larger, more legible UI
        try:
            ctk.set_window_scaling(1.0)
            ctk.set_widget_scaling(1.15)
        except Exception:
            pass

        # Title
        self.label = ctk.CTkLabel(
            self, text="✨ SmartDesk AI - Voice Assistant ✨", 
            font=("Segoe UI", 34, "bold")
        )
        self.label.pack(pady=(20, 15))

        # Frame for buttons
        self.button_frame = ctk.CTkFrame(self, corner_radius=16)
        self.button_frame.pack(pady=(5, 12))

        self.start_button = ctk.CTkButton(
            self.button_frame,
            text="🎙 Say Hello_Shri",
            width=260,
            height=52,
            font=("Segoe UI", 18, "bold"),
            command=self.start_assistant
        )
        self.start_button.grid(row=0, column=0, padx=10, pady=10)

        self.stop_button = ctk.CTkButton(
            self.button_frame,
            text="🛑 Stop Assistant",
            width=260,
            height=52,
            fg_color="#d11a2a",
            hover_color="#a80f1c",
            font=("Segoe UI", 18, "bold"),
            command=self.stop_assistant,
            state="disabled"
        )
        self.stop_button.grid(row=0, column=1, padx=10, pady=10)

        # Chat display area
        self.chat_frame = ctk.CTkFrame(self, corner_radius=16)
        self.chat_frame.pack(pady=12, padx=8, fill="both", expand=True)

        self.chat_box = ctk.CTkTextbox(
            self.chat_frame,
            width=920,
            height=520,
            corner_radius=16,
            font=("Consolas", 14),
            wrap="word",
        )
        self.chat_box.pack(padx=18, pady=18, fill="both", expand=True)
        self.chat_box.insert("end", "💬 SmartDesk AI is ready. Press 'Say Hello_Shri' to begin!\n\n")

        # System info (battery + time)
        self.sys_info = ctk.CTkLabel(
            self,
            text=self.get_system_info(),
            font=("Consolas", 14),
            text_color="#00c3ff"
        )
        self.sys_info.pack(pady=(4, 12))
        self.after(5000, self.update_system_info)

        # Process placeholder
        self.assistant_process = None
        self._recent_lines = deque(maxlen=10)
        self._last_user_msg = None
        self._last_ai_msg = None
        self._last_sys_msg = None

    # 🧠 System info
    def get_system_info(self):
        battery = psutil.sensors_battery()
        percent = battery.percent if battery else "N/A"
        plugged = "🔌" if battery and battery.power_plugged else ""
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"🕒 {now}  |  🔋 {percent}% {plugged}"

    def update_system_info(self):
        self.sys_info.configure(text=self.get_system_info())
        self.after(5000, self.update_system_info)

    # 💬 Chat-style logging
    def log_user(self, text):
        if text == self._last_user_msg:
            return
        self.chat_box.insert("end", f"🧑 You: {text}\n", "user")
        self.chat_box.see("end")
        self._last_user_msg = text

    def log_assistant(self, text):
        if text == self._last_ai_msg:
            return
        self.chat_box.insert("end", f"🤖 Shri: {text}\n\n", "assistant")
        self.chat_box.see("end")
        self._last_ai_msg = text

    def log_system(self, text):
        # Suppress noisy/duplicate system lines
        noisy_patterns = [
            r"^🚀 Launching SmartDesk AI|^✅ Assistant started successfully|^💬 SmartDesk AI is ready",
            r"^SYSTEM: Listening for your command|^SYSTEM: Speak your command",
            r"^Assistant: Listening for your command",
        ]
        for pat in noisy_patterns:
            if re.search(pat, text):
                return
        if text == self._last_sys_msg:
            return
        self.chat_box.insert("end", f"⚙️ {text}\n", "system")
        self.chat_box.see("end")
        self._last_sys_msg = text

    # 🎙 Start Assistant
    def start_assistant(self):
        if self.assistant_process:
            self.log_system("⚠ Assistant already running.")
            return

        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.log_system("🚀 Launching SmartDesk AI...")

        Thread(target=self.run_assistant, daemon=True).start()

    def run_assistant(self):
        try:
            python_exe = sys.executable
            env = os.environ.copy()
            env["PYTHONIOENCODING"] = "utf-8"
            self.assistant_process = subprocess.Popen(
                [python_exe, "-u", ASSISTANT_SCRIPT],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                encoding="utf-8",
                errors="replace",
                env=env,
            )

            self.log_system("✅ Assistant started successfully.")

            for line in self.assistant_process.stdout:
                if not line.strip():
                    continue

                raw = line.strip()

                # De-duplicate exact recent lines
                if raw in self._recent_lines:
                    continue

                # Normalize common prefixes from backend
                lower = raw.lower()
                if lower.startswith("user:") or lower.startswith("🗣 you said:"):
                    user_msg = raw.split(":", 1)[1].strip() if ":" in raw else raw
                    self.log_user(user_msg)
                elif lower.startswith("assistant:") or lower.startswith("🤖 response:") or lower.startswith("🤖 shri:") or lower.startswith("shri:"):
                    # Strip known prefixes
                    for p in ["ASSISTANT:", "🤖 Response:", "🤖 Shri:", "Shri:"]:
                        if raw.startswith(p):
                            raw = raw[len(p):].strip()
                    self.log_assistant(raw)
                else:
                    self.log_system(raw)

                self._recent_lines.append(raw)

        except Exception as e:
            self.log_system(f"❌ Error starting assistant: {e}")

        finally:
            self.assistant_process = None
            self.start_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
            self.log_system("🛑 Assistant stopped or exited.\n")

    def stop_assistant(self):
        if self.assistant_process:
            self.assistant_process.terminate()
            self.log_system("🛑 Assistant stopped by user.")
        else:
            self.log_system("⚠ No assistant process running.")

        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")
        self.assistant_process = None

    def on_close(self):
        if self.assistant_process:
            self.assistant_process.terminate()
        self.destroy()


if __name__ == "__main__":
    app = SmartDeskUI()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()
