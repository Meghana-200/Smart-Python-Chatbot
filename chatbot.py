from datetime import datetime
import random

tasks = []

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the computer get cold? It forgot to close its windows!"
]

quotes = [
    "Believe in yourself.",
    "Success comes from consistent effort.",
    "Never stop learning."
]

facts = [
    "Python was created by Guido van Rossum.",
    "The Earth revolves around the Sun.",
    "GitHub was launched in 2008."
]

qa = {
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is github": "GitHub is a platform for hosting code repositories.",
    "what is java": "Java is an object-oriented programming language.",
    "who created you": "I was created by Meghana as a Python project."
}

print("🤖 SMART PYTHON CHATBOT")
print("Type 'help' to see commands.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    with open("chat_history.txt", "a") as file:
        file.write("You: " + user + "\n")

    if user in ["hi", "hello", "hey"]:
        response = "Hello! How can I help you?"

    elif user == "how are you":
        response = "I am fine. Thank you!"

    elif user == "what is your name":
        response = "I am Smart Python ChatBot."

    elif user == "date":
        response = datetime.now().strftime("%d-%m-%Y")

    elif user == "time":
        response = datetime.now().strftime("%H:%M:%S")

    elif user == "joke":
        response = random.choice(jokes)

    elif user == "quote":
        response = random.choice(quotes)

    elif user == "fact":
        response = random.choice(facts)

    elif user in qa:
        response = qa[user]

    elif user == "calculator":
        try:
            num1 = float(input("First Number: "))
            op = input("Operator (+,-,*,/): ")
            num2 = float(input("Second Number: "))

            if op == "+":
                response = str(num1 + num2)
            elif op == "-":
                response = str(num1 - num2)
            elif op == "*":
                response = str(num1 * num2)
            elif op == "/":
                response = str(num1 / num2)
            else:
                response = "Invalid Operator"
        except:
            response = "Invalid Input"

    elif user == "quiz":
        answer = input(
            "What does CPU stand for?\n"
            "a) Central Processing Unit\n"
            "b) Computer Processing Unit\n"
            "c) Central Program Unit\n"
            "Answer: "
        ).lower()

        if answer == "a":
            response = "Correct Answer!"
        else:
            response = "Wrong Answer! Correct answer is Central Processing Unit."

    elif user == "add task":
        task = input("Enter Task: ")
        tasks.append(task)
        response = "Task Added Successfully."

    elif user == "show tasks":
        if tasks:
            response = "\n".join(tasks)
        else:
            response = "No Tasks Available."

    elif user == "password":
        chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
        password = "".join(random.choice(chars) for i in range(8))
        response = "Generated Password: " + password

    elif user == "age":
        birth_year = int(input("Enter Birth Year: "))
        age = datetime.now().year - birth_year
        response = f"Your Age is {age}"

    elif user == "about":
        response = """
Project Name : Smart Python ChatBot
Developer    : Meghana
Language     : Python
"""

    elif user == "help":
        response = """
AVAILABLE COMMANDS

hi
hello
how are you
what is your name
date
time
joke
quote
fact
what is python
what is ai
what is github
what is java
who created you
calculator
quiz
add task
show tasks
password
age
about
help
bye
"""

    elif user in ["bye", "exit", "quit"]:
        response = "Goodbye! Have a Nice Day."
        print("🤖 Bot:", response)
        break

    else:
        response = "Sorry, I don't understand that."

    print("🤖 Bot:", response)

    with open("chat_history.txt", "a") as file:
        file.write("Bot: " + response + "\n")