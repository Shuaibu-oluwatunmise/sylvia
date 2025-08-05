#!/usr/bin/env python3
"""
Sylvia Voice Assistant - Entry Point
Day 1: Working prototype with proper structure
"""

import speech_recognition as sr
import pyttsx3
import pyautogui
import threading
import time
import subprocess
import os
import sys

class SylviaAssistant:
    def __init__(self):
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.tts = pyttsx3.init()
        self.tts.setProperty('rate', 180)  # Speaking rate
        self.tts.setProperty('volume', 0.8)  # Volume level
        
        # Set up microphone
        print("Adjusting for ambient noise... Please wait.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Microphone calibrated!")
        
        # Command mapping
        self.commands = {
            # App launching
            'open notepad': lambda: subprocess.Popen(['notepad.exe']),
            'open chrome': lambda: self.open_app('chrome.exe'),
            'open calculator': lambda: subprocess.Popen(['calc.exe']),
            'open file explorer': lambda: subprocess.Popen(['explorer.exe']),
            'open discord': lambda: self.open_app('Discord.exe'),
            
            # Window management
            'minimize window': lambda: pyautogui.hotkey('win', 'down'),
            'maximize window': lambda: pyautogui.hotkey('win', 'up'),
            'close window': lambda: pyautogui.hotkey('alt', 'f4'),
            'switch window': lambda: pyautogui.hotkey('alt', 'tab'),
            
            # System controls
            'lock computer': lambda: subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation']),
            'show desktop': lambda: pyautogui.hotkey('win', 'd'),
            
            # Volume controls
            'volume up': lambda: pyautogui.press('volumeup'),
            'volume down': lambda: pyautogui.press('volumedown'),
            'mute': lambda: pyautogui.press('volumemute'),
            
            # Media controls
            'play pause': lambda: pyautogui.press('playpause'),
            'next track': lambda: pyautogui.press('nexttrack'),
            'previous track': lambda: pyautogui.press('prevtrack'),
            
            # Discord commands
            'mute myself': lambda: pyautogui.hotkey('ctrl', 'shift', 'm'),
            'deafen': lambda: pyautogui.hotkey('ctrl', 'shift', 'd'),
            'end call': lambda: pyautogui.hotkey('ctrl', 'shift', 'h'),
            'turn on camera': lambda: pyautogui.hotkey('ctrl', 'shift', 'o'),
            'turn off camera': lambda: pyautogui.hotkey('ctrl', 'shift', 'o'),
            
            # Special commands
            'stop listening': lambda: self.stop_listening(),
            'restart': lambda: self.restart(),
            'what can you do': lambda: self.list_commands(),
        }
        
        self.listening = True
        self.wake_word = "sylvia"
        
    def speak(self, text):
        """Convert text to speech"""
        print(f"Sylvia: {text}")
        self.tts.say(text)
        self.tts.runAndWait()
    
    def open_app(self, app_name):
        """Try to open an application by name"""
        try:
            subprocess.Popen([app_name])
        except FileNotFoundError:
            # Try common installation paths for different apps
            common_paths = [
                f"C:\\Program Files\\Google\\Chrome\\Application\\{app_name}",
                f"C:\\Program Files (x86)\\Google\\Chrome\\Application\\{app_name}",
                f"C:\\Users\\{os.getenv('USERNAME')}\\AppData\\Local\\Discord\\{app_name}",
                f"C:\\Program Files\\Discord\\{app_name}",
            ]
            
            for path in common_paths:
                if os.path.exists(path):
                    subprocess.Popen([path])
                    return
            
            # If not found, try using Windows search
            pyautogui.hotkey('win', 's')
            time.sleep(0.5)
            pyautogui.write(app_name.replace('.exe', ''))
            time.sleep(0.5)
            pyautogui.press('enter')
    
    def listen_for_wake_word(self):
        """Listen for the wake word 'Sylvia'"""
        with self.microphone as source:
            try:
                # Listen for audio with timeout
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                
                # Recognize speech
                text = self.recognizer.recognize_google(audio).lower()
                
                # Check if wake word is in the text
                if self.wake_word in text:
                    print(f"Wake word detected: {text}")
                    self.speak("Yes?")
                    return True
                    
            except sr.WaitTimeoutError:
                # Normal timeout, continue listening
                pass
            except sr.UnknownValueError:
                # Could not understand audio
                pass
            except sr.RequestError as e:
                print(f"Error with speech recognition service: {e}")
                time.sleep(1)
        
        return False
    
    def listen_for_command(self):
        """Listen for a command after wake word is detected"""
        print("Listening for command...")
        
        with self.microphone as source:
            try:
                # Listen with longer timeout for command
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                
                # Recognize the command
                command = self.recognizer.recognize_google(audio).lower()
                print(f"Command recognized: '{command}'")
                
                return command
                
            except sr.WaitTimeoutError:
                self.speak("I didn't hear anything. Try again.")
                return None
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't understand that.")
                return None
            except sr.RequestError as e:
                print(f"Error with speech recognition service: {e}")
                self.speak("Sorry, I'm having trouble with speech recognition.")
                return None
    
    def execute_command(self, command):
        """Execute a recognized command"""
        # Find the best matching command
        best_match = None
        best_score = 0
        
        for cmd_key in self.commands:
            # Simple word matching - count common words
            cmd_words = set(cmd_key.split())
            command_words = set(command.split())
            common_words = cmd_words.intersection(command_words)
            score = len(common_words) / len(cmd_words)
            
            if score > best_score and score > 0.5:  # At least 50% match
                best_match = cmd_key
                best_score = score
        
        if best_match:
            try:
                print(f"Executing: {best_match}")
                self.commands[best_match]()
                if best_match != 'what can you do':  # Don't say "done" after listing commands
                    self.speak("Done!")
            except Exception as e:
                print(f"Error executing command: {e}")
                self.speak("Sorry, I couldn't do that.")
        else:
            self.speak("I don't know how to do that yet. Say 'what can you do' to hear available commands.")
    
    def list_commands(self):
        """List available commands"""
        categories = {
            'Apps': ['open notepad', 'open chrome', 'open calculator', 'open discord'],
            'Windows': ['minimize window', 'maximize window', 'close window', 'switch window'],
            'Volume': ['volume up', 'volume down', 'mute'],
            'Discord': ['mute myself', 'deafen', 'end call', 'turn on camera'],
            'System': ['lock computer', 'show desktop']
        }
        
        self.speak("Here's what I can do:")
        for category, commands in categories.items():
            print(f"\n{category}:")
            for cmd in commands:
                print(f"  - {cmd}")
    
    def stop_listening(self):
        """Stop the assistant"""
        self.listening = False
        self.speak("Goodbye!")
    
    def restart(self):
        """Restart the assistant"""
        self.speak("Restarting...")
        os.execv(sys.executable, ['python'] + sys.argv)
    
    def run(self):
        """Main loop"""
        self.speak("Hello! Sylvia is ready. Say 'Hey Sylvia' to get my attention.")
        
        while self.listening:
            # Listen for wake word
            if self.listen_for_wake_word():
                # Wake word detected, now listen for command
                command = self.listen_for_command()
                
                if command:
                    self.execute_command(command)
                
                # Small delay before listening for wake word again
                time.sleep(0.5)

def main():
    """Main function"""
    print("=" * 50)
    print("      SYLVIA VOICE ASSISTANT - v0.1")
    print("=" * 50)
    print("\nStarting Sylvia...")
    print("Say 'Hey Sylvia' followed by a command")
    print("Say 'Sylvia what can you do' to hear all commands")
    print("Say 'Sylvia stop listening' to quit")
    print("-" * 50)
    
    try:
        assistant = SylviaAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\nStopping Sylvia...")

if __name__ == "__main__":
    main()