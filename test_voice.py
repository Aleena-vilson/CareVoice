import speech_recognition as sr

recognizer = sr.Recognizer()

recognizer.flac_converter = r"C:\Users\aleen\AppData\Local\Microsoft\WinGet\Packages\Xiph.FLAC_Microsoft.Winget.Source_8wekyb3d8bbwe\flac-1.5.0-win\Win64\flac.exe"

with sr.Microphone() as source:

    print("Adjusting microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

    print("Say something...")

    audio = recognizer.listen(source)


try:
    text = recognizer.recognize_google(audio)

    print("You said:", text)


except sr.UnknownValueError:
    print("Could not understand")


except Exception as e:
    print("Error:", e)