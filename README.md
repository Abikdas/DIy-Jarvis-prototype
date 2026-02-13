# 🤖 JARVIS - Voice & Spacebar Activated App Launcher

Launch your favorite applications with your voice and spacebar! Say "JARVIS" then press SPACE to control your workspace like Tony Stark.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

## 🎯 How It Works

**Launch Apps:**
1. Say "**JARVIS**" 🎤
2. Press **SPACE twice** (quickly) ⌨️⌨️
3. Watch your apps open! 🚀

**Close All & Return to Desktop:**
1. Say "**JARVIS**" 🎤
2. Press **SPACE thrice** (quickly) ⌨️⌨️⌨️
3. All apps close, desktop restored! 🏠

**Smart Behavior:**
- If you use the close command first, it just closes everything and returns to desktop
- Apps continue running even if you stop the script
- Only closes apps that were launched by JARVIS
- Spacebar presses must be within 2 seconds

## ✨ Features

- 🎤 **Voice Wake Word** - Say "JARVIS" to activate
- ⌨️ **Spacebar Detection** - Simple keyboard input for commands
- 🚀 **Multi-App Launch** - Opens multiple apps simultaneously
- 🌐 **Website Support** - Open specific websites in browser
- 🔒 **Background Processes** - Apps stay open after script stops
- 🏠 **Desktop Restore** - Returns to clean desktop on close
- 🎯 **Smart Process Tracking** - Closes only launched apps
- ⚙️ **Easy Configuration** - Simple list-based setup

## 📦 Installation

### Prerequisites

1. **Python 3.7+** installed on your system

2. **Install required packages:**

```bash
pip install SpeechRecognition pyaudio psutil pynput
```

**Note for PyAudio installation issues:**

- **Windows**: Download wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
  ```bash
  pip install PyAudio-0.2.11-cp39-cp39-win_amd64.whl
  ```

- **macOS**: 
  ```bash
  brew install portaudio
  pip install pyaudio
  ```

- **Linux**:
  ```bash
  sudo apt-get install portaudio19-dev python3-pyaudio
  pip install pyaudio
  ```

### Quick Start

1. Clone the repository:
```bash
git clone https://github.com/yourusername/jarvis-launcher.git
cd jarvis-launcher
```

2. Run the script:
```bash
python jarvis_launcher.py
```

## ⚙️ Configuration Guide

### Step 1: Find Your Application Paths

**Windows - Find .exe path:**
1. Right-click app shortcut → Properties
2. Copy the path from "Target" field
3. Or use Task Manager → Details tab → right-click → Open file location

**Example paths:**
```python
Chrome: r"C:\Program Files\Google\Chrome\Application\chrome.exe"
VSCode: r"C:\Users\YourUsername\AppData\Local\Programs\Microsoft VS Code\Code.exe"
Spotify: r"C:\Users\YourUsername\AppData\Roaming\Spotify\Spotify.exe"
```

### Step 2: Edit the Configuration

Open `jarvis_launcher.py` and find the **CONFIGURATION SECTION** (around line 10):

```python
# ============================================================================
# CONFIGURATION SECTION - EDIT YOUR APPLICATIONS HERE
# ============================================================================

APPLICATIONS = {
    # ===== BROWSERS & WEBSITES =====
    "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    
    # To open websites, add URL after browser path:
    "YouTube": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://youtube.com",
    "Gmail": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://gmail.com",
    "GitHub": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://github.com",
    
    # ===== YOUR APPS HERE =====
    "VSCode": r"C:\Path\To\Your\VSCode.exe",
    "Spotify": r"C:\Path\To\Your\Spotify.exe",
    "Discord": r"C:\Path\To\Your\Discord.exe",
}

# WHICH APPS TO LAUNCH (Edit this list)
APPS_TO_LAUNCH = [
    "Chrome",
    "YouTube",
    "Spotify",
    "VSCode",
    # Add more app names here
]
```

### Step 3: Configure What to Launch

Edit the `APPS_TO_LAUNCH` list with app names from `APPLICATIONS`:

```python
APPS_TO_LAUNCH = [
    "Chrome",           # Launch Chrome browser
    "YouTube",          # Open YouTube in Chrome
    "Spotify",          # Launch Spotify
    "Discord",          # Launch Discord
    "VSCode",           # Launch VS Code
]
```

## 📝 Configuration Examples

### Example 1: Developer Workspace

```python
APPLICATIONS = {
    "VSCode": r"C:\Users\YourName\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "GitHub": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://github.com",
    "Terminal": r"C:\Windows\System32\cmd.exe",
    "Spotify": r"C:\Users\YourName\AppData\Roaming\Spotify\Spotify.exe",
}

APPS_TO_LAUNCH = [
    "VSCode",
    "Chrome", 
    "GitHub",
    "Terminal",
    "Spotify",
]
```

### Example 2: Content Creator Setup

```python
APPLICATIONS = {
    "OBS": r"C:\Program Files\obs-studio\bin\64bit\obs64.exe",
    "Discord": r"C:\Users\YourName\AppData\Local\Discord\app-1.0.9000\Discord.exe",
    "Spotify": r"C:\Users\YourName\AppData\Roaming\Spotify\Spotify.exe",
    "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "YouTube": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://studio.youtube.com",
}

APPS_TO_LAUNCH = [
    "OBS",
    "Discord",
    "Spotify",
    "YouTube",
]
```

### Example 3: Student Setup

```python
APPLICATIONS = {
    "Word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "Excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "GoogleDrive": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://drive.google.com",
    "Notion": r"C:\Users\YourName\AppData\Local\Programs\Notion\Notion.exe",
}

APPS_TO_LAUNCH = [
    "Word",
    "Chrome",
    "GoogleDrive",
    "Notion",
]
```

## 🎛️ Advanced Settings

### Change Wake Word

Find this section in the code (around line 48):

```python
# ============================================================================
# SETTINGS
# ============================================================================

WAKE_WORD = "jarvis"           # Wake word (case insensitive)
SPACEBAR_TIMEOUT = 2.0         # Seconds to wait for spacebar presses
```

You can change the wake word:
```python
WAKE_WORD = "computer"  # Or "assistant", "alfred", etc.
```

### Adjust Spacebar Timeout

If you need more time between spacebar presses:
```python
SPACEBAR_TIMEOUT = 3.0  # Give yourself 3 seconds instead of 2
```

## 🚀 Creating an Executable

To create a standalone `.exe`:

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --name="JARVIS" jarvis_launcher.py

# Find your executable in dist/ folder
```

**For icon:**
```bash
pyinstaller --onefile --icon=jarvis.ico --name="JARVIS" jarvis_launcher.py
```

## 🎯 Usage Examples

### Basic Usage

1. Start the script:
```bash
python jarvis_launcher.py
```

2. Wait for "🎤 Listening for wake word..."

3. Say **"JARVIS"**

4. Press **SPACE** twice quickly ⌨️⌨️

5. Apps launch automatically! 🚀

### Closing Apps

1. Say **"JARVIS"**

2. Press **SPACE** three times quickly ⌨️⌨️⌨️

3. All apps close, desktop restored! 🏠

### Visual Feedback

```
You say: "JARVIS"
Screen shows: "✅ Wake word 'JARVIS' detected!"
Screen shows: "⌨️  Press SPACE 2x (launch) or 3x (close)..."

You press: SPACE SPACE
Screen shows: "   SPACE 1   SPACE 2"
Screen shows: "✅ Detected 2 spacebar press(es)"
Screen shows: "📋 LAUNCH COMMAND DETECTED"

Apps launch! 🚀
```

## 🔧 Troubleshooting

### Voice Not Recognized

**Problem:** Wake word not detected

**Solutions:**
- Speak clearly: "JARVIS" (not "jarvis" in a whisper)
- Check microphone is working (test in Windows Sound Settings)
- Move closer to microphone
- Reduce background noise
- Wait for "Listening..." message before speaking

### Spacebar Not Detected

**Problem:** Spacebar presses not registering

**Solutions:**
- Make sure terminal/console window has focus
- Press spacebar quickly within 2 seconds
- Don't press too fast (give 0.2s between presses)
- Check if `pynput` is installed: `pip install pynput`

### "Already Running" Message

**Problem:** Can't launch apps, says already running

**Solution:** 
1. Say "JARVIS"
2. Press SPACE three times ⌨️⌨️⌨️
3. Then try launching again

### App Won't Launch

**Problem:** Application doesn't open

**Solutions:**
- Check file path is correct (copy from file properties)
- Use raw string: `r"C:\Path\To\App.exe"`
- Check if file exists at that location
- Run script as administrator if needed
- Check the console for error messages

### PyAudio Installation Fails

**Problem:** `pip install pyaudio` fails

**Solutions:**
- Windows: Download `.whl` from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- macOS: `brew install portaudio` first
- Linux: `sudo apt-get install portaudio19-dev python3-pyaudio`

### Microphone Permission Denied

**Problem:** Can't access microphone

**Solutions:**
- Windows: Settings → Privacy → Microphone → Allow apps
- macOS: System Preferences → Security & Privacy → Microphone
- Linux: Check `pavucontrol` input devices

## 🎨 Use Cases

### 🏢 Work Mode
Launch all work apps at once:
- Email client
- Slack/Teams
- Project management tools
- Code editor

### 🎮 Gaming Mode
Open gaming setup:
- Steam/Epic Games
- Discord
- Spotify
- Browser for guides

### 📚 Study Mode
Start study environment:
- Note-taking apps
- Browser with educational sites
- Music for focus
- Document editors

### 🎥 Streaming Setup
Launch streaming workspace:
- OBS Studio
- Chat applications
- Music player
- Browser dashboards

## ⌨️ Keyboard Shortcuts

- `Ctrl+C` - Stop the script (apps keep running)
- `SPACE` (after JARVIS) - Trigger commands

## 🐛 Known Limitations

1. **Window Focus**: Terminal must have focus for spacebar to work
2. **Internet Required**: Voice recognition uses Google's API (needs internet)
3. **Microphone Required**: Obviously needs a working microphone
4. **Quick Presses**: Must press spacebar within 2 seconds

## 🔒 Privacy & Security

- Voice data is sent to Google for speech recognition
- Keyboard input is only monitored for spacebar
- No data is stored or logged by this script
- Apps run with your user permissions

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Offline voice recognition
- GUI for configuration
- Profile system (work/gaming/study profiles)
- Custom key combinations
- Multi-language support

## 📝 Future Features

- [ ] Offline voice recognition with Vosk
- [ ] GUI configuration tool
- [ ] Multiple profiles (work, gaming, study)
- [ ] Custom key combinations
- [ ] System tray integration
- [ ] Mobile app for remote control
- [ ] Schedule-based auto-launch
- [ ] Voice feedback responses

## 📄 License

MIT License - Feel free to modify and distribute!

## 👨‍💻 Author

Created for productivity enthusiasts who want to feel like Tony Stark! 🦾

---

## 💡 Pro Tips

1. **Practice the Timing**: Get comfortable with the spacebar rhythm (quick but not too fast)
2. **Keep Terminal Visible**: Make sure the console window is in view to see feedback
3. **Test Each App First**: Launch apps manually to ensure paths are correct
4. **Start Small**: Begin with 2-3 apps, then add more
5. **Quiet Environment**: Works best with minimal background noise
6. **Quick Succession**: Press spacebar quickly but with slight gaps

## 🎬 Quick Setup Guide

1. Install Python & dependencies
   ```bash
   pip install SpeechRecognition pyaudio psutil pynput
   ```

2. Find your app .exe paths (right-click → Properties → Target)

3. Edit `APPLICATIONS` dictionary in the script

4. Edit `APPS_TO_LAUNCH` list

5. Run script: 
   ```bash
   python jarvis_launcher.py
   ```

6. Say "**JARVIS**" then press **SPACE** twice

7. Enjoy! 🎉

## 📺 Example Workflow

```
You: "JARVIS"
💻 ✅ Wake word detected!
💻 ⌨️  Press SPACE 2x or 3x...

You: [SPACE] [SPACE]
💻    SPACE 1   SPACE 2
💻 ✅ Detected 2 spacebar presses
💻 📋 LAUNCH COMMAND DETECTED

🚀 Chrome opens
🚀 YouTube opens in new tab
🚀 Spotify starts playing
🚀 VS Code launches

[Work for a few hours...]

You: "JARVIS"
You: [SPACE] [SPACE] [SPACE]
💻    SPACE 1   SPACE 2   SPACE 3
💻 ✅ Detected 3 spacebar presses
💻 📋 CLOSE COMMAND DETECTED

🔴 All apps close
🏠 Desktop restored
```

---

**The perfect blend of voice and keyboard control!** 🎤⌨️🚀

*"Sometimes you gotta run before you can walk." - Tony Stark*
