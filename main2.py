#Rule Based AI Python Chatbot

import datetime 
import time

name = input("welcome, enter your name : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning, ", name)
elif 11 <= presentHour <= 17:
    print("Good Afternoon", name)
elif 17 <= presentHour <= 20:
    print("Good Evening", name)
else:
    print("Good night", name)  


print("Hello! Welcome to your chatbot")
print("you can ask me basic question, Type 'bye' to exit from the bot")

#chatbot Memory Creation [dictionary of responses]

responses = {
    "hello": "Hi, welcome. How can i help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am smart chatbox",
    "motivate me": "keep going. Every bug of your project makes you a better developer",
    "happy": "great to hear that",
    "what is functions" : "Go and read chapter 7"
}

#Method/Function to get response of chatBot
def getresponseofbot(userquestion):
    userQuestion = userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
    return "I am not able to tell that yet. I am stil in learning mode"
4
#take user input

while True:
    userInput = input("Please ask your questions:")
    reply = getresponseofbot(userInput)
    print("Bot Response :", reply)

    if "bye" in userInput.lower():
        break