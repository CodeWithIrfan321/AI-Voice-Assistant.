import speech_recognition as sr

print("Available microphones:")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"{index}: {name}")
def listen_command():
    r = sr.Recognizer()
    mic_index = 4  # replace 4 with your actual mic index from Step 1
    with sr.Microphone(device_index=mic_index) as source:
        print(f"Listening on mic index {mic_index}...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-US")
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Could not connect to the speech service.")
        return ""
