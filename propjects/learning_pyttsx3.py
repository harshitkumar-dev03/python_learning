#method 1
import pyttsx3 

engine = pyttsx3.init()

# engine.say("hey there my name is robo speaker")
# engine.runAndWait()
# print("Speaking completed!")

# method 2.

# import pyttsx3 as f
# f.speak("I will speak this text")

# modules in pyttsx3

# rate = engine.getProperty('rate')
# print(rate)
# engine.setProperty('rate',50)



# volume = engine.getProperty('volume')
# print(volume)
# engine.setProperty('volume',2.5)
# engine.say("volume is incresed")
# engine.runAndWait()

# VOICE
voices = engine.getProperty('voices')       # getting details of current voice
#engine.setProperty('voice', voices[0].id)  # changing index, changes voices. o for male
engine.setProperty('voice', voices[1].id) 



engine.say("hey i am a female")
engine.runAndWait()
engine.stop()
