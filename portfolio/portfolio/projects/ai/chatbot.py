# A simple rule-based chatbot using a class
class ChatBot:
    def __init__(self):
        self.replies = {
            "hi": "Hello!",
            "name": "I am a simple bot.",
            "college": "College is a great place to learn.",
        }

    def reply(self, message):
        return self.replies.get(message.lower(), "Sorry, I don't understand.")


bot = ChatBot()
print("Type hi, name, college or bye")
while True:
    text = input("You: ")
    if text.lower() == "bye":
        print("Bot: Bye!")
        break
    print("Bot:", bot.reply(text))
