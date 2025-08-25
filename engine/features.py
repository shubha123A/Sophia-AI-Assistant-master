import os
import re
import sqlite3
import webbrowser
from playsound import playsound
import eel

from engine.command import speak
from engine.config import ASSISTANT_NAME
import pywhatkit as kit


conn = sqlite3.connect("sophia.db")
cursor = conn.cursor()

# Sound function for playing assistant start
def playAssistantSound():
    music_dir = "www\\assets\\audio\\start_sound.mp3"
    playsound(music_dir)

# Click sound for mic button
@eel.expose
def playClickSound():
    music_dir = "www\\assets\\audio\\click_sound.mp3"
    playsound(music_dir)


def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "").strip().lower()

    if query != "":
        try:
            # ✅ Direct WhatsApp check
            if "whatsapp" in query:
                speak("Opening WhatsApp")
                try:
                    os.startfile("WhatsApp.exe")   # Desktop app
                except:
                    webbrowser.open("https://web.whatsapp.com")  # Fallback
                return

            # ✅ Handle specific apps
            app_paths = {
                "file manager": "explorer",
                "explorer": "explorer",
                "this pc": "shell:MyComputerFolder",
                "network": "shell:NetworkPlacesFolder",
                "control panel": "control",
                "telegram": r"C:\\Users\\%USERNAME%\\AppData\\Roaming\\Telegram Desktop\\Telegram.exe",
                "powerpoint": "powerpnt",
                "settings": "ms-settings:",
                "command prompt": "cmd",
                "cmd": "cmd",
                "microsoft store": "ms-windows-store:",
                "photos": "ms-photos:",
                "calculator": "calc",
                "calendar": "outlookcal:",
                "clock": "ms-clock:",
                "paint": "mspaint",
                "vlc": r"C:\\Program Files\\VideoLAN\\VLC\\vlc.exe",
                "microsoft edge": "msedge",
                "edge": "msedge",
                "media player": "mswindowsmusic:",
                "teams": r"C:\\Users\\%USERNAME%\\AppData\\Local\\Microsoft\\Teams\\current\\Teams.exe",
                "vs code": r"C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
                "visual studio code": r"C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
                "camera": "microsoft.windows.camera:",
                "onedrive": r"C:\\Users\\%USERNAME%\\AppData\\Local\\Microsoft\\OneDrive\\OneDrive.exe",
                "phone link": "ms-phone:",
                "copilot": "ms-copilot:",
                "outlook": "outlook",
                "spotify": r"C:\\Users\\%USERNAME%\\AppData\\Roaming\\Spotify\\Spotify.exe",
                "ubuntu": "ubuntu",
                "turboc++": r"C:\\TURBOC3\\TurboC++.exe",
                "pycharm": r"C:\\Program Files\\JetBrains\\PyCharm Community Edition 2024.1\\bin\\pycharm64.exe",
                "phpstorm": r"C:\\Program Files\\JetBrains\\PhpStorm 2024.1\\bin\\phpstorm64.exe",
                "recycle bin": "shell:RecycleBinFolder",
                "mongodb": r"C:\\Program Files\\MongoDB\\Server\\7.0\\bin\\mongodb.exe",
                "postman": r"C:\\Users\\%USERNAME%\\AppData\\Local\\Postman\\Postman.exe"
            }

            if query in app_paths:
                speak("Opening " + query)
                os.system(f'start "" "{app_paths[query]}"')
                return

            # ✅ Check sys_command table for local apps
            cursor.execute('SELECT path FROM sys_command WHERE LOWER(name) = ?', (query,))
            results = cursor.fetchall()

            if len(results) != 0:
                speak("Opening " + query)
                os.startfile(results[0][0])
                return

            # ✅ Check web_command table for websites
            cursor.execute('SELECT url FROM web_command WHERE LOWER(name) = ?', (query,))
            results = cursor.fetchall()
            
            if len(results) != 0:
                speak("Opening " + query)
                webbrowser.open(results[0][0])
                return

            # ✅ Fallback
            speak("Opening " + query)
            try:
                os.system('start ' + query)
            except Exception as e:
                speak(f"Unable to open {query}. Error: {str(e)}")

        except Exception as e:
            speak(f"Something went wrong: {str(e)}")


def PlayYoutube(query):
    search_term = extract_yt_term(query)
    if search_term:
        speak("Playing " + search_term + " on YouTube")
        kit.playonyt(search_term)
    else:
        speak("Sorry, I couldn't find.")


def extract_yt_term(command):
    pattern = r'play\s+(.*?)\s+on\s+youtube'
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1) if match else None
