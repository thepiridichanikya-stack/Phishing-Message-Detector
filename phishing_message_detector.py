
message = input("Enter a sample message: ")

suspicious_words = [
    "urgent",
    "password",
    "verify your account",
    "claim your prize",
    "click here"
]

message = message.lower()

count = 0

for word in suspicious_words:
    if word in message:
        count += 1

if count >= 2:
    print("Warning: Suspicious message detected!")

elif count == 1:
    print("Caution: Message needs further checking.")

else:
    print("No listed warning signs detected.")

