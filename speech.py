import subprocess


def say(text):
    print(f"[SPEECH] {text}")
    subprocess.run(["say", text])
