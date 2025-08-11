First = input("What is your first name? ")
Family = input("What is your family name? ")
Year = input("When were you born? ")

Username = First.lower() + Family.lower() + Year

print(f"Hi there {First} {Family} your username is {Username}")