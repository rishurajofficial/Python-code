import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("hii mai rishu hu aur aapke karta dharta ham hi hai toh dil dimag aur sarir ab bas hamare liye hi kaam karegi")
engine.runAndWait()