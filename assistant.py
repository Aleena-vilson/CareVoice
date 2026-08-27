import whisper
import pyttsx3
import sounddevice as sd
import soundfile as sf
import tempfile
import os
from datetime import datetime


print("Loading Whisper model...")

#model = whisper.load_model(
 #   "tiny",
  #  download_root="whisper_models"
#)


engine = pyttsx3.init()


def speak(text):

    print("Assistant:", text)

    engine.say(text)
    engine.runAndWait()



def listen():

    print("Listening...")


    duration = 5
    sample_rate = 16000


    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )

    sd.wait()


    filename = tempfile.mktemp(
        suffix=".wav"
    )


    sf.write(
        filename,
        audio,
        sample_rate
    )


    result = model.transcribe(filename)


    text = result["text"].lower().strip()


    os.remove(filename)


    print("You:", text)

    return text



def process_command(command):


    if "hello" in command or "hi" in command:

        return "Hello. How can I help you today?"



    elif "time" in command:

        return (
            "The current time is "
            + datetime.now().strftime("%I:%M %p")
        )



    elif "medicine" in command:

        return (
            "Your next medicine reminder "
            "is at 8 PM. "
            "You have 2 hours remaining."
        )



    elif "help" in command:

        return (
            "Emergency detected. "
            "I will notify your caregiver."
        )



    elif "food" in command:

        return (
            "I will send a food assistance "
            "request to your caregiver."
        )


    else:

        return "Sorry, I did not understand."