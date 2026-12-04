# Demo 5: make your laptop talk.
# Type something and your laptop says it out loud. Turn your volume up!

import platform
import subprocess


def say(text):
    """Say the text out loud, using the voice built into Windows or Mac."""
    if platform.system() == "Windows":
        text = text.replace("'", "''")  # PowerShell needs '' for a single '
        command = (
            "Add-Type -AssemblyName System.Speech; "
            "(New-Object System.Speech.Synthesis.SpeechSynthesizer)"
            f".Speak('{text}')"
        )
        subprocess.run(["powershell", "-Command", command])
    elif platform.system() == "Darwin":  # Darwin means Mac
        subprocess.run(["say", text])
    else:
        print("(Sorry, talking only works on Windows and Mac)")


name = input("What is your name? ")
say(f"Hello {name}! Welcome to the Python course.")

for i in range(100):
    words = input("What should I say? (type quit to stop) ")
    if words == "quit":
        say("Goodbye!")
        break
    say(words)
