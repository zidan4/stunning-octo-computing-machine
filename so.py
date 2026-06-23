import pyttsx3

engine = pyttsx3.init()
msg = input("Enter message to speak: ")
speed = int( input("Enter, speed(100-300)") )

engine.setProperty("rate", speed)
engine.say(msg)
engine.runAndWait()