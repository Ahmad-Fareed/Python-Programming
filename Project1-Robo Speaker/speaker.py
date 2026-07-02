import platform
import time

def speak(text):
    if platform.system() == "Darwin":
        import os

        os.system(f'say "{text}"')
        return

    import pyttsx3

    engine = pyttsx3.init()
    for i in text:
        engine.say(text)
        engine.runAndWait()
        time.sleep(100)


if __name__ == "__main__":
    while True:
        print("What you want to speak")
        command=input()
        if command!="q":
            speak(command)
        else:
            print("Exiting")
