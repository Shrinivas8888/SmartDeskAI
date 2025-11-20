import os
import random
import datetime
import webbrowser
import subprocess
import shutil
import platform
import psutil
import pyautogui
import ctypes
import sys
import requests
from tts import TextToSpeech


class CommandHandler:
    def __init__(self, tts: TextToSpeech):
        self.tts = tts

        # 🧠 Keyword → Function mapping
        self.actions = {
            "time": self.tell_time,
            "date": self.tell_date,
            "notepad": self.open_notepad,
            "calculator": self.open_calculator,
            "browser": self.open_browser,
            "youtube": self.open_youtube,
            "music": self.play_music,
            "whatsapp": self.open_whatsapp,
            "this pc": self.open_this_pc,
            "chrome": self.open_chrome,
            "visual studio code": self.open_vscode,
            "chatgpt": self.open_chatgpt,
            "portfolio": self.open_portfolio,
            "github": self.open_github,
            "word": self.open_word,
            "terminal": self.open_terminal,
            "spotify": self.open_spotify,
            "create folder": self.create_folder,
            "delete": self.delete_item,
            "search": self.search_files,
            "shutdown": self.shutdown_pc,
            "restart": self.restart_pc,
            "lock": self.lock_pc,
            "screenshot": self.take_screenshot,
            "downloads": self.open_downloads,
            "documents": self.open_documents,
            "desktop": self.open_desktop,
            "motivate": self.motivate_me,
            "admin": self.request_admin,
            "elevate": self.request_admin,
            "weather": self.get_weather,
            "system info": self.system_info,
            "battery": self.check_battery,
            "camera": self.open_camera,
            "joke": self.tell_joke,
            "note": self.take_note,
        }

    # ✅ Admin & Privileges
    def is_admin(self):
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            return False

    def run_as_admin(self, executable: str, args: str = ""):
        try:
            ret = ctypes.windll.shell32.ShellExecuteW(None, "runas", executable, args, None, 1)
            return int(ret) > 32
        except Exception:
            return False

    def request_admin(self):
        if self.is_admin():
            return "Already running with administrator privileges"
        python_exe = sys.executable
        script_path = os.path.abspath(__file__)
        if self.run_as_admin(python_exe, f'"{script_path}"'):
            return "Requesting administrator permission"
        else:
            return "Administrator permission denied"

    # 🕒 Core Functions
    def tell_time(self):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {now}"

    def tell_date(self):
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}"

    # 🖥️ App Launchers
    def open_notepad(self, file_path: str = None):
        try:
            if not file_path:
                # Default to the same notes file used by take_note in the project root
                file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.txt")

            # Ensure the file exists
            if not os.path.exists(file_path):
                with open(file_path, "a", encoding="utf-8"):
                    pass

            # Read file contents (best-effort)
            content = ""
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read().strip()
            except Exception:
                content = ""

            # Open in Notepad
            subprocess.Popen(["notepad.exe", file_path])

            # Optionally speak a short preview
            if content:
                preview = content[:400]
                self.tts.speak(preview)
                return f"Opening Notepad. File '{os.path.basename(file_path)}' has content."
            else:
                return f"Opening Notepad. File '{os.path.basename(file_path)}' is empty."
        except Exception as e:
            return f"Unable to open Notepad: {e}"
    def open_calculator(self): subprocess.Popen(["calc.exe"]); return "Opening Calculator"
    def open_browser(self): webbrowser.open("https://www.google.com"); return "Opening Browser"
    def open_youtube(self): webbrowser.open("https://www.youtube.com"); return "Opening YouTube"

    def play_music(self):
        music_folder = os.path.join(os.path.expanduser("~"), "Music")
        if not os.path.exists(music_folder):
            return "Music folder not found"
        mp3_files = [f for f in os.listdir(music_folder) if f.endswith(".mp3")]
        if mp3_files:
            song = random.choice(mp3_files)
            os.startfile(os.path.join(music_folder, song))
            return f"Playing {song}"
        else:
            return "No music found in Music folder"

    def open_whatsapp(self):
        # Try protocol handler first (most reliable across versions)
        try:
            ret = os.system("start whatsapp:")
            if ret == 0:
                return "Opening WhatsApp"
        except Exception:
            pass
        # Fallback to AppsFolder link
        try:
            subprocess.Popen(["explorer.exe", "shell:AppsFolder/5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App"]) 
            return "Opening WhatsApp"
        except Exception:
            return "WhatsApp not found"

    def open_this_pc(self): subprocess.Popen(["explorer.exe"]); return "Opening This PC"
    def open_chrome(self):
        try:
            # Try via PATH
            subprocess.Popen(["cmd", "/c", "start", "", "chrome"], shell=False)
            return "Opening Chrome"
        except Exception:
            # Fallback to default installation path
            path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            if os.path.exists(path):
                subprocess.Popen([path])
                return "Opening Chrome"
            webbrowser.open("https://www.google.com")
            return "Opening Browser"

    def open_vscode(self):
        # Try 'code' from PATH first
        try:
            subprocess.Popen(["cmd", "/c", "start", "", "code"], shell=False)
            return "Opening Visual Studio Code"
        except Exception:
            pass
        # Fallback common install paths
        candidates = [
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Microsoft VS Code", "Code.exe"),
            r"C:\Program Files\Microsoft VS Code\Code.exe",
        ]
        for c in candidates:
            if c and os.path.exists(c):
                subprocess.Popen([c])
                return "Opening Visual Studio Code"
        self.tts.speak("Visual Studio Code not found")
        return "Visual Studio Code not found"
    def open_chatgpt(self): os.system("start chatgpt:"); return "Opening ChatGPT"
    def open_portfolio(self): webbrowser.open("https://shrisolapure.free.nf/"); return "Opening Portfolio"
    def open_github(self):
        # Try GitHub Desktop via common path or open website as fallback
        candidates = [
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "GitHubDesktop", "GitHubDesktop.exe"),
            r"C:\Program Files\GitHub Desktop\GitHubDesktop.exe",
        ]
        for c in candidates:
            if c and os.path.exists(c):
                subprocess.Popen([c])
                return "Opening GitHub Desktop"
        webbrowser.open("https://github.com")
        return "Opening GitHub"

    def open_word(self):
        try:
            subprocess.Popen(["cmd", "/c", "start", "", "winword"], shell=False)
            return "Opening Microsoft Word"
        except Exception:
            candidates = [
                r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
                r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE",
            ]
            for c in candidates:
                if os.path.exists(c):
                    subprocess.Popen([c])
                    return "Opening Microsoft Word"
        return "Microsoft Word not found"
    def open_terminal(self): subprocess.Popen(["cmd.exe"]); return "Opening Command Prompt"
    def open_spotify(self): os.system("start spotify:"); return "Opening Spotify"

    # 🗂 File Management (voice-friendly)
    def create_folder(self, name: str = None, parent_dir: str = None):
        try:
            if not parent_dir:
                parent_dir = os.path.expanduser("~")

            if not name:
                self.tts.speak("What should the folder be named?")
                from app import listen_user
                name = listen_user().strip()

            if not name:
                return "No folder name provided."

            invalid_chars = '<>:"/\\|?*'
            for ch in invalid_chars:
                name = name.replace(ch, "")

            folder_path = os.path.join(parent_dir, name)
            if os.path.exists(folder_path):
                return f"Folder '{folder_path}' already exists."

            os.makedirs(folder_path, exist_ok=True)
            return f"Folder '{folder_path}' created successfully."
        except Exception as e:
            return f"Unable to create folder: {e}"

    def delete_item(self, target: str = None):
        try:
            if not target:
                self.tts.speak("Please tell me the name or path of the file or folder to delete.")
                from app import listen_user
                target = listen_user().strip()

            if not target:
                return "No file or folder name provided."

            if not os.path.exists(target):
                possible = os.path.join(os.path.expanduser("~"), target)
                if os.path.exists(possible):
                    target = possible
                else:
                    return f"Item not found: {target}"

            self.tts.speak(f"Are you sure you want to delete {os.path.basename(target)}? Say yes to confirm.")
            from app import listen_user
            confirmation = listen_user().lower()

            if "yes" in confirmation or "delete" in confirmation or "confirm" in confirmation:
                if os.path.isdir(target):
                    shutil.rmtree(target)
                else:
                    os.remove(target)
                return f"Deleted '{target}' successfully."
            else:
                return "Deletion cancelled."
        except Exception as e:
            return f"Unable to delete item: {e}"

    def search_files(self, query: str = None, start_dir: str = None, max_results: int = 50):
        try:
            if not query:
                self.tts.speak("What should I search for?")
                from app import listen_user
                query = listen_user().strip()

            if not query:
                return "No search query provided."

            if not start_dir:
                start_dir = os.path.expanduser("~")

            found = []
            for root, dirs, files in os.walk(start_dir):
                for name in files + dirs:
                    if query.lower() in name.lower():
                        found.append(os.path.join(root, name))
                        if len(found) >= max_results:
                            break
                if len(found) >= max_results:
                    break

            if not found:
                return f"No matching files or folders found for '{query}' in {start_dir}."

            summary = "\n".join(found[:max_results])
            return f"Found {len(found)} results (showing up to {max_results}):\n{summary}"
        except Exception as e:
            return f"Search failed: {e}"

    # ⚙️ System Operations
    def shutdown_pc(self): os.system("shutdown /s /t 5"); return "Shutting down system"
    def restart_pc(self): os.system("shutdown /r /t 5"); return "Restarting system"
    def lock_pc(self): ctypes.windll.user32.LockWorkStation(); return "Locking PC"

    def take_screenshot(self):
        name = f"screenshot_{datetime.datetime.now().strftime('%H%M%S')}.png"
        pyautogui.screenshot(name)
        return f"Screenshot saved as {name}"

    # 📂 Folder Shortcuts
    def open_downloads(self):
        os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))
        return "Opening Downloads"

    def open_documents(self):
        os.startfile(os.path.join(os.path.expanduser("~"), "Documents"))
        return "Opening Documents"

    def open_desktop(self):
        os.startfile(os.path.join(os.path.expanduser("~"), "Desktop"))
        return "Opening Desktop"

    # 💬 Motivation / Entertainment
    def motivate_me(self):
        quotes = [
            "Believe in yourself, you are unstoppable!",
            "The best way to predict the future is to create it.",
            "Success doesn’t come to you, you go to it.",
            "Push yourself, because no one else is going to do it for you."
        ]
        return random.choice(quotes)

    def tell_joke(self):
        jokes = [
            "Why do programmers hate nature? It has too many bugs.",
            "Why do Java developers wear glasses? Because they don’t C#.",
            "I told my computer I needed a break, and it said — no problem, I’ll go to sleep!"
        ]
        return random.choice(jokes)

    # 🧠 Smart / AI-like Commands
    def get_weather(self):
        try:
            self.tts.speak("Please tell me the city name for weather information.")
            print("🎤 Listening for city name...")
            from app import listen_user
            city = listen_user()

            if not city:
                self.tts.speak("I did not hear any city name.")
                return "No city name received."

            url = f"https://wttr.in/{city}?format=3"
            response = requests.get(url, timeout=5)
            result = response.text

            self.tts.speak(f"The weather in {city} is {result} ")
            return result

        except Exception as e:
            self.tts.speak("Sorry, I could not fetch the weather.")
            return f"Unable to fetch weather information: {e}"

    def system_info(self):
        info = f"System: {platform.system()}, Version: {platform.version()}, Processor: {platform.processor()}"
        return info

    def check_battery(self):
        battery = psutil.sensors_battery()
        if battery:
            percent = battery.percent
            plugged = "charging" if battery.power_plugged else "not charging"
            return f"Battery is at {percent}% and {plugged}"
        else:
            return "Battery information not available"

    def open_camera(self):
        try:
            subprocess.Popen("start microsoft.windows.camera:", shell=True)
            return "Opening Camera"
        except Exception:
            return "Unable to open Camera"

    def take_note(self):
        self.tts.speak("What should I write in your note?")
        from app import listen_user
        note = listen_user()
        if not note:
            return "No note content provided."
        with open("notes.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now()}: {note}\n")
        return "Note saved successfully"

    # 🧩 Default fallback
    def run(self, text):
        text = text.lower()
        for keyword, action in self.actions.items():
            if keyword in text:
                return action()
        return "Sorry, I didn't understand that."
