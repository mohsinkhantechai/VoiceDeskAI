import speech_recognition as sr
import pyttsx3
import pyautogui
import subprocess
import os
import time
import webbrowser
import cv2
from datetime import datetime

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, phrase_time_limit=6)

    languages = ["en-US", "ur-PK", "ps-AF"]

    for lang in languages:
        try:
            command = r.recognize_google(audio, language=lang).lower()
            print(f"You said ({lang}):", command)
            return command
        except:
            pass

    return ""

def open_app(name):
    apps = {
        "chrome": "chrome",
        "google": "chrome",
        "edge": "msedge",
        "notepad": "notepad",
        "calculator": "calc",
        "camera": "microsoft.windows.camera:",
        "vs code": "code",
        "visual studio code": "code",
        "file explorer": "explorer",
        "explorer": "explorer",
        "settings": "ms-settings:",
        "control panel": "control",
        "task manager": "taskmgr",
        "word": "winword",
        "ms word": "winword",
        "excel": "excel",
        "ms excel": "excel",
        "powerpoint": "powerpnt",
        "ms powerpoint": "powerpnt",
        "paint": "mspaint",
        "cmd": "cmd"
    }

    for key, value in apps.items():
        if key in name:
            speak(f"Opening {key}")
            os.system(f"start {value}")
            return

    speak("App not found")

def close_app(name):
    apps = {
        "chrome": "chrome.exe",
        "google": "chrome.exe",
        "edge": "msedge.exe",
        "notepad": "notepad.exe",
        "calculator": "CalculatorApp.exe",
        "camera": "WindowsCamera.exe",
        "vs code": "Code.exe",
        "visual studio code": "Code.exe",
        "word": "WINWORD.EXE",
        "excel": "EXCEL.EXE",
        "powerpoint": "POWERPNT.EXE",
        "paint": "mspaint.exe",
        "cmd": "cmd.exe"
    }

    for key, value in apps.items():
        if key in name:
            speak(f"Closing {key}")
            os.system(f"taskkill /f /im {value}")
            return

    if "window" in name or "current" in name:
        pyautogui.hotkey("alt", "f4")
        return

    speak("Close command not found")

def search_google(command):
    query = command
    remove_words = [
        "search", "search this", "google search", "search on google",
        "open chrome and search", "chrome search"
    ]

    for word in remove_words:
        query = query.replace(word, "")

    query = query.strip()

    if query == "":
        speak("What should I search?")
        return

    speak("Searching " + query)
    webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))

def take_picture():
    speak("Opening camera and taking picture")
    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        speak("Camera not found")
        return

    time.sleep(2)
    ret, frame = cam.read()

    if ret:
        folder = os.path.join(os.path.expanduser("~"), "Pictures")
        os.makedirs(folder, exist_ok=True)

        filename = "voice_picture_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"
        path = os.path.join(folder, filename)

        cv2.imwrite(path, frame)
        speak("Picture saved in Pictures folder")
        print("Saved:", path)
    else:
        speak("Failed to take picture")

    cam.release()
    cv2.destroyAllWindows()

def go_desktop():
    speak("Going to desktop")
    pyautogui.hotkey("win", "d")

def open_desktop_folder():
    speak("Opening desktop folder")
    os.startfile(os.path.join(os.path.expanduser("~"), "Desktop"))

def open_downloads():
    speak("Opening downloads")
    os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))

def type_text(command):
    text = command.replace("type", "", 1).strip()
    pyautogui.write(text, interval=0.03)

speak("Assistant started. I can listen in English, Urdu, and Pashto.")

while True:
    command = listen()

    if command == "":
        continue

    # Urdu/Pashto simple replacements
    command = command.replace("کروم کھولو", "open chrome")
    command = command.replace("کروم بند کرو", "close chrome")
    command = command.replace("ڈیسک ٹاپ", "desktop")
    command = command.replace("سیٹنگ", "settings")
    command = command.replace("کنٹرول پینل", "control panel")
    command = command.replace("تصویر", "picture")
    command = command.replace("کیمرا", "camera")

    # Open commands
    if command.startswith("open") or "go to settings" in command or "go to control panel" in command:
        open_app(command)

    # Close commands
    elif command.startswith("close"):
        close_app(command)

    # Chrome search
    elif "search" in command or "google" in command:
        search_google(command)

    # Camera
    elif "take picture" in command or "take photo" in command or "capture photo" in command:
        take_picture()

    elif "open camera" in command:
        open_app("camera")

    elif "close camera" in command:
        close_app("camera")

    # Desktop/folders
    elif "go to desktop" in command or "show desktop" in command or command == "desktop":
        go_desktop()

    elif "open desktop folder" in command:
        open_desktop_folder()

    elif "open downloads" in command or "go to downloads" in command:
        open_downloads()

    # Browser/window control
    elif "new tab" in command:
        pyautogui.hotkey("ctrl", "t")

    elif "close tab" in command:
        pyautogui.hotkey("ctrl", "w")

    elif "next tab" in command:
        pyautogui.hotkey("ctrl", "tab")

    elif "previous tab" in command:
        pyautogui.hotkey("ctrl", "shift", "tab")

    elif "refresh" in command:
        pyautogui.press("f5")

    elif "back" in command:
        pyautogui.hotkey("alt", "left")

    elif "forward" in command:
        pyautogui.hotkey("alt", "right")

    # Keyboard/mouse
    elif "click" in command:
        pyautogui.click()

    elif "double click" in command:
        pyautogui.doubleClick()

    elif "right click" in command:
        pyautogui.rightClick()

    elif "scroll down" in command:
        pyautogui.scroll(-5)

    elif "scroll up" in command:
        pyautogui.scroll(5)

    elif "copy" in command:
        pyautogui.hotkey("ctrl", "c")

    elif "paste" in command:
        pyautogui.hotkey("ctrl", "v")

    elif "cut" in command:
        pyautogui.hotkey("ctrl", "x")

    elif "select all" in command:
        pyautogui.hotkey("ctrl", "a")

    elif "save" in command:
        pyautogui.hotkey("ctrl", "s")

    elif "undo" in command:
        pyautogui.hotkey("ctrl", "z")

    elif command.startswith("type"):
        type_text(command)

    # System
    elif "switch window" in command:
        pyautogui.hotkey("alt", "tab")

    elif "close current window" in command or "close this window" in command:
        pyautogui.hotkey("alt", "f4")

    elif "minimize" in command:
        pyautogui.hotkey("win", "down")

    elif "maximize" in command:
        pyautogui.hotkey("win", "up")

    elif "volume up" in command:
        pyautogui.press("volumeup")

    elif "volume down" in command:
        pyautogui.press("volumedown")

    elif "mute" in command:
        pyautogui.press("volumemute")

    elif "lock laptop" in command:
        os.system("rundll32.exe user32.dll,LockWorkStation")

    elif "stop assistant" in command or "exit assistant" in command:
        speak("Stopping assistant")
        break

    else:
        speak("Command not recognized")

    time.sleep(0.3)