import sys
import argparse

# # # Create the parser
# parser = argparse.ArgumentParser(description="Greet a user with their name and age.")

# # Add arguments
# parser.add_argument("name", type=str, help="Your name")
# parser.add_argument("age", type=int, help="Your age")

# # Parse arguments
# args = parser.parse_args()

# # Use the arguments
# print(f"Hello, {args.name}! You are {args.age} years old.")

# framename; hello_person.py
# import argparse


# parser = argparse.ArgumentParser(description="provides a personal greeting.")
# parser.add_argument("-n", "--name", metavar="name", help="the name of the person to greet", required=True)
# args = parser.parse_args()
# msg = f"Hello, {args.name}!"
# print(msg) # import argparse


def hello(name, lang):
    greetings = {
        "english": "Hello",
        "spanish": "Hola",
        "french": "Bonjour",
        "german": "Hallo",
    }
    greeting = greetings.get(lang.lower(), "Hello")
    if not name.strip():
        raise ValueError("Name cannot be empty")
    return f"{greeting}, {name}!"


parser = argparse.ArgumentParser(description="provides a personal greeting.")
parser.add_argument(
    "-n",
    "--name",
    metavar="name",
    help="the name of the person to greet",
    required=True,
)
parser.add_argument(
    "-l",
    "--lang",
    metavar="language",
    required=False,
    default="english",
    choices=["english", "spanish", "french", "german"],
    help="language for greeting (default: english)",
)

args = parser.parse_args()
try:
    result = hello(args.name, args.lang)
    print(result)
except ValueError as e:
    print(f"Error: {e}")

# hello(args.name, args.lang)
