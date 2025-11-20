# Shri ML Voice Assistant - Installation Guide

## Quick Installation

1. **Run the installer** (as administrator for best results):
   ```
   install.bat
   ```

2. **That's it!** Your voice assistant will now:
   - Create `hello_shri.exe` in the current folder
   - Set up auto-startup so it runs when you log in
   - Be ready to respond to "Hello Shri" wake word

## Manual Installation

If you prefer to do it step by step:

### Step 1: Build the Executable
```bash
build_exe.bat
```
This will:
- Install all required Python packages
- Create `hello_shri.exe` using PyInstaller
- Place the executable in the current directory

### Step 2: Set Up Auto-Startup
```bash
setup_autostart.bat
```
This will:
- Create a startup shortcut
- Make the assistant start automatically when you log in

## Usage

1. **Start the assistant**: Run `hello_shri.exe`
2. **Wake word**: Say "Hello Shri" to activate
3. **Commands**: After the wake word, say your command
4. **Exit**: Press Ctrl+C

## Features

Your voice assistant can:
- Tell time and date
- Open applications (Notepad, Calculator, Browser, etc.)
- Play music from your Music folder
- Take screenshots
- Check system info and battery
- Create/delete folders
- And much more!

## Troubleshooting

### If the build fails:
- Make sure Python is installed and in PATH
- Run `pip install -r requirements.txt` manually
- Check that all dependencies are installed

### If auto-startup doesn't work:
- Run `setup_autostart.bat` as administrator
- Manually create a shortcut in the startup folder
- Check Windows startup settings

### If voice recognition doesn't work:
- Check microphone permissions
- Ensure internet connection (for Google Speech Recognition)
- Try adjusting microphone sensitivity

## File Structure

```
Shri ML/
├── hello_shri.exe          # Main executable
├── app.py                  # Original app entry point
├── main.py                 # Optimized entry point
├── commands.py             # Command handlers
├── tts.py                  # Text-to-speech
├── stt.py                  # Speech-to-text
├── wakeword.py             # Wake word detection
├── assets/                 # Wake word models
├── requirements.txt        # Python dependencies
├── hello_shri.spec         # PyInstaller spec
├── build_exe.bat           # Build script
├── setup_autostart.bat     # Auto-startup setup
└── install.bat             # Complete installer
```

## Performance Tips

- The executable is optimized for faster startup
- Wake word detection runs continuously in the background
- Voice commands are processed quickly after wake word
- The assistant uses minimal system resources when idle

Enjoy your voice assistant! 🎉

