"""
JARVIS - Voice & Spacebar Activated Application Launcher
Wake command: Say "JARVIS" + Press SPACE twice = Launch apps
Close command: Say "JARVIS" + Press SPACE thrice = Close all apps and return to desktop
"""

import speech_recognition as sr
import subprocess
import time
import os
import psutil
import sys
from pynput import keyboard
import threading

# ============================================================================
# CONFIGURATION SECTION - EDIT YOUR APPLICATIONS HERE
# ============================================================================

# ADD YOUR APPLICATIONS HERE
# Format: "App Name": "Full path to executable or command"
APPLICATIONS = {
    # ===== BROWSERS & WEBSITES =====
    "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "Firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",
    
    # To open specific websites, add them like this:
    "YouTube": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://youtube.com",
    "Gmail": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://gmail.com",
    "GitHub": r"C:\Program Files\Google\Chrome\Application\chrome.exe https://github.com",
    
    # ===== PRODUCTIVITY APPS =====
    "Notepad": r"C:\Windows\System32\notepad.exe",
    "Calculator": r"C:\Windows\System32\calc.exe",
    "VSCode": r"C:\Users\YourUsername\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    
    # ===== MICROSOFT OFFICE =====
    "Word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "Excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "PowerPoint": r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
    
    # ===== MEDIA & COMMUNICATION =====
    "Spotify": r"C:\Users\YourUsername\AppData\Roaming\Spotify\Spotify.exe",
    "Discord": r"C:\Users\YourUsername\AppData\Local\Discord\app-1.0.9000\Discord.exe",
    "Slack": r"C:\Users\YourUsername\AppData\Local\slack\slack.exe",
    
    # ===== DEVELOPMENT TOOLS =====
    "PyCharm": r"C:\Program Files\JetBrains\PyCharm\bin\pycharm64.exe",
    "Git Bash": r"C:\Program Files\Git\git-bash.exe",
    
    # ===== FILE MANAGERS =====
    "File Explorer": r"C:\Windows\explorer.exe",
}

# WHICH APPS TO LAUNCH (Edit this list with app names from above)
APPS_TO_LAUNCH = [
    "Chrome",           # Launch Chrome browser
    "YouTube",          # Open YouTube in Chrome
    "Notepad",          # Launch Notepad
    "Calculator",       # Launch Calculator
    # "Spotify",        # Uncomment to launch Spotify
    # "Discord",        # Uncomment to launch Discord
    # "VSCode",         # Uncomment to launch VS Code
]

# ============================================================================
# SETTINGS
# ============================================================================

WAKE_WORD = "jarvis"           # Wake word (case insensitive)
SPACEBAR_TIMEOUT = 2.0         # Seconds to wait for spacebar presses

# ============================================================================
# DO NOT EDIT BELOW THIS LINE UNLESS YOU KNOW WHAT YOU'RE DOING
# ============================================================================

class JarvisLauncher:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.launched_processes = []  # Track launched processes
        
        # Spacebar detection variables
        self.space_presses = 0
        self.waiting_for_space = False
        self.space_timer = None
        self.keyboard_listener = None
        
        print("=" * 70)
        print("JARVIS APP LAUNCHER INITIALIZED")
        print("=" * 70)
        print(f"Wake word: Say 'JARVIS' (or jarvis, jar-vis, etc.)")
        print("Launch command: Say wake word + Press SPACE twice")
        print("Close command: Say wake word + Press SPACE thrice")
        print("=" * 70)
        
        # Adjust for ambient noise (more sensitive)
        print("\n🎤 Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            # Make it more sensitive to pick up speech
            self.recognizer.energy_threshold = 300  # Lower = more sensitive
            self.recognizer.dynamic_energy_threshold = True
        print("✅ Calibration complete!\n")
        
        # Start keyboard listener
        self.start_keyboard_listener()
    
    def start_keyboard_listener(self):
        """Start listening for spacebar presses"""
        self.keyboard_listener = keyboard.Listener(on_press=self.on_key_press)
        self.keyboard_listener.start()
    
    def on_key_press(self, key):
        """Handle keyboard input"""
        try:
            if key == keyboard.Key.space and self.waiting_for_space:
                self.space_presses += 1
                print(f"   SPACE {self.space_presses}", end="", flush=True)
                
                # Reset timer on each press
                if self.space_timer:
                    self.space_timer.cancel()
                
                # Start new timer
                self.space_timer = threading.Timer(SPACEBAR_TIMEOUT, self.process_space_presses)
                self.space_timer.start()
                
        except AttributeError:
            pass
    
    def process_space_presses(self):
        """Process the spacebar presses after timeout"""
        if not self.waiting_for_space:
            return
        
        print(f"\n✅ Detected {self.space_presses} spacebar press(es)\n")
        
        if self.space_presses == 2:
            print("📋 LAUNCH COMMAND DETECTED\n")
            threading.Thread(target=self.launch_applications, daemon=True).start()
        
        elif self.space_presses == 3:
            print("📋 CLOSE COMMAND DETECTED\n")
            threading.Thread(target=self.close_all_applications, daemon=True).start()
        
        else:
            print(f"⚠️  Expected 2 or 3 presses, got {self.space_presses}\n")
        
        # Reset
        self.waiting_for_space = False
        self.space_presses = 0
    
    def listen_for_wake_word(self):
        """Listen for the wake word 'JARVIS'"""
        print("🎤 Listening for wake word...", end=" ", flush=True)
        
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=3)
                
                try:
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"\n   Heard: '{text}'")
                    
                    # More flexible matching - check if any part sounds like jarvis
                    wake_variants = [WAKE_WORD, "jarvis", "jar vis", "jarvas", "jarvice"]
                    
                    if any(variant in text for variant in wake_variants):
                        print(f"✅ Wake word detected! ('{text}')")
                        print(f"⌨️  Now press SPACE:")
                        print(f"   • 2 times = LAUNCH apps")
                        print(f"   • 3 times = CLOSE apps")
                        return True
                    else:
                        print(f"   ❌ Not the wake word (expected '{WAKE_WORD}')\n")
                    
                except sr.UnknownValueError:
                    print("(couldn't understand)\n")
                except sr.RequestError as e:
                    print(f"\n⚠️  Speech recognition error: {e}\n")
                
            except sr.WaitTimeoutError:
                print("(timeout)\n")
        
        return False
    
    def wait_for_spacebar(self):
        """Wait for spacebar presses"""
        self.space_presses = 0
        self.waiting_for_space = True
        
        # Wait for timeout or completion
        start_time = time.time()
        while self.waiting_for_space and (time.time() - start_time < SPACEBAR_TIMEOUT + 1):
            time.sleep(0.1)
    
    def launch_applications(self):
        """Launch all configured applications"""
        print("\n" + "=" * 70)
        print("🚀 LAUNCHING APPLICATIONS")
        print("=" * 70)
        
        if not APPS_TO_LAUNCH:
            print("⚠️  No applications configured to launch!")
            print("   Please edit APPS_TO_LAUNCH in the script.\n")
            return
        
        # Check if apps already running
        if len(self.launched_processes) > 0:
            print("⚠️  Applications already running!")
            print(f"   Use close command (JARVIS + SPACE 3x) to close them first.\n")
            print("=" * 70)
            return
        
        for app_name in APPS_TO_LAUNCH:
            if app_name not in APPLICATIONS:
                print(f"⚠️  '{app_name}' not found in APPLICATIONS config. Skipping...")
                continue
            
            app_path = APPLICATIONS[app_name]
            
            try:
                print(f"▶️  Launching {app_name}...", end=" ")
                
                # Launch the application
                if " http" in app_path.lower():
                    # It's a browser with URL
                    parts = app_path.split(" ", 1)
                    process = subprocess.Popen(
                        [parts[0], parts[1]],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        stdin=subprocess.DEVNULL,
                        creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
                    )
                else:
                    # Regular application
                    process = subprocess.Popen(
                        app_path,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        stdin=subprocess.DEVNULL,
                        creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
                    )
                
                # Store process info
                self.launched_processes.append({
                    'name': app_name,
                    'pid': process.pid,
                    'path': app_path
                })
                
                print("✅")
                time.sleep(0.5)  # Small delay between launches
                
            except FileNotFoundError:
                print(f"❌ File not found!")
                print(f"   Please check the path: {app_path}")
            except Exception as e:
                print(f"❌ Error: {e}")
        
        print("\n✅ All applications launched successfully!")
        print(f"📊 Total apps launched: {len(self.launched_processes)}")
        print("=" * 70)
        print()
    
    def close_all_applications(self):
        """Close all launched applications and return to desktop"""
        print("\n" + "=" * 70)
        print("🔴 CLOSING ALL APPLICATIONS")
        print("=" * 70)
        
        # Method 1: Close tracked processes
        closed_count = 0
        for proc_info in self.launched_processes:
            try:
                print(f"⏹️  Closing {proc_info['name']}...", end=" ")
                
                # Try to find and kill the process
                try:
                    parent = psutil.Process(proc_info['pid'])
                    # Kill all child processes
                    for child in parent.children(recursive=True):
                        child.kill()
                    parent.kill()
                    print("✅")
                    closed_count += 1
                except psutil.NoSuchProcess:
                    print("⚠️  Already closed")
                
            except Exception as e:
                print(f"❌ Error: {e}")
        
        # Method 2: Find and close by executable name
        if APPS_TO_LAUNCH:
            print("\n🔍 Scanning for any remaining application processes...")
            
            for app_name in APPS_TO_LAUNCH:
                if app_name not in APPLICATIONS:
                    continue
                    
                try:
                    app_path = APPLICATIONS[app_name]
                    # Extract executable name
                    exe_name = os.path.basename(app_path.split()[0])
                    
                    # Find all processes with this name
                    for proc in psutil.process_iter(['pid', 'name']):
                        try:
                            if proc.info['name'].lower() == exe_name.lower():
                                print(f"   Found {exe_name} (PID: {proc.info['pid']}) - Closing...", end=" ")
                                proc.kill()
                                print("✅")
                                closed_count += 1
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            continue
                            
                except Exception:
                    continue
        
        # Clear the list
        self.launched_processes.clear()
        
        # Show desktop (Windows only)
        if os.name == 'nt':
            print("\n🏠 Returning to desktop...")
            subprocess.run(['powershell', '-Command', 
                          '(New-Object -ComObject Shell.Application).MinimizeAll()'],
                          capture_output=True)
        
        print(f"\n✅ Closed {closed_count} application(s)")
        print("🏠 Desktop restored!")
        print("=" * 70)
        print()
    
    def run(self):
        """Main loop"""
        print("\n🎯 JARVIS is now active and listening...\n")
        
        try:
            while True:
                # Listen for wake word
                if self.listen_for_wake_word():
                    # Wait for spacebar presses
                    self.wait_for_spacebar()
                
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\n\n👋 JARVIS shutting down...")
            if self.keyboard_listener:
                self.keyboard_listener.stop()
            print("   Applications will continue running.")
            print("   Use close command to close them.\n")
            sys.exit(0)

def main():
    """Main entry point"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║              JARVIS APP LAUNCHER v3.0                            ║
║              Voice + Spacebar Activated                          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
    """)
    
    # Check if configuration is needed
    if not APPS_TO_LAUNCH:
        print("⚠️  WARNING: No applications configured to launch!")
        print("   Please edit the APPS_TO_LAUNCH list in the script.\n")
        input("Press Enter to exit...")
        return
    
    print("📋 Configured to launch:")
    for app in APPS_TO_LAUNCH:
        print(f"   • {app}")
    print()
    
    print("🎤 How to use:")
    print("   1. Say 'JARVIS'")
    print("   2. Press SPACE twice quickly to LAUNCH apps")
    print("   3. Press SPACE thrice quickly to CLOSE apps")
    print()
    
    # Start JARVIS
    jarvis = JarvisLauncher()
    jarvis.run()

if __name__ == "__main__":
    main()
