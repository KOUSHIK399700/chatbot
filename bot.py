from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
from cleaner import clean_corpus

CORPUS_FILE = [
    "chat.txt", 
    "chat1.txt", 
    "chat2.txt", 
    "chat3.txt", 
    "chat4.txt"
    ]

chatbot = ChatBot("Chatpot")

trainer = ListTrainer(chatbot)

# Train chatbot
cleaned_corpus = clean_corpus(CORPUS_FILE)
trainer.train(cleaned_corpus)

# Chat loop
exit_conditions = (":q", "quit", "exit")

while True:
    query = input("> ")

    if query in exit_conditions:
        break
    else:
        response = chatbot.get_response(query)
        print("Bot:", response)