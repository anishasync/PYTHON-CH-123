# Install an external module and use it to perform an operation of your interest.


# install external module like pyttsx3 2.90
# terminal ma janni ani py -m pip install pyttsx3 garni



import pyttsx3
# initialize the pyttsx3 engine
engine = pyttsx3.init()
# set the properties of the engine
engine.say("Mero name Anisha Poudel ho")
engine.runAndWait()