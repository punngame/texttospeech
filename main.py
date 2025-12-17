import pyttsx3

data = input("Enter text here : \n")

engine = pyttsx3.init()
engine.say(data)
engine.runAndWait()