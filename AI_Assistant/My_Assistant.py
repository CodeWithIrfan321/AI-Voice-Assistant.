import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import time

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    mic_index = 4  # Explicitly use microphone index 4
    try:
        with sr.Microphone(device_index=mic_index) as source:
            print(f"Listening on mic index {mic_index}...")
            r.adjust_for_ambient_noise(source, duration=1)  # Calibrate noise
            # Wait max 5 seconds for phrase to start, listen max 5 seconds
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        print("Recognizing...")
        command = r.recognize_google(audio, language="en-US")
        print(f"You said: {command}")
        return command.lower()

    except sr.WaitTimeoutError:
        speak("Listening timed out, please try again.")
        return ""

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""

    except sr.RequestError:
        speak("Could not connect to the speech service.")
        return ""

    except Exception as e:
        print(f"Unexpected error: {e}")
        speak("An error occurred, please try again.")
        return ""

def open_app(command):
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad.")
    elif "open chrome" in command:
        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        if os.path.exists(chrome_path):
            os.startfile(chrome_path)
            speak("Opening Chrome.")
        else:
            speak("Chrome is not found in the default location.")
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()
    else:
        speak("I don't recognize that command.")

if __name__ == "__main__":
    speak("Hello, I am Jarvis. How can I help you?")
    while True:
        user_command = listen_command()
        if user_command:
            open_app(user_command)
        else:
            # Wait a moment before listening again to avoid flooding
            time.sleep(1)
            continue
