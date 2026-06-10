#ask the user for their name
name = input("What is your name? ")
#ask the user for their age
age = int(input("How old are you? "))

if age >= 18:   
    print(f"Hello {name}, you are an adult.")
else:
    print(f"Hello {name}, you are a minor.")