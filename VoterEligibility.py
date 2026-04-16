def VoterEligibility():
    name = input("Enter your name")
    age = int(input("Enter your age:"))

    if age>=18:
        print("You are eligible for vote")
    else:
        print("You are not eligible")

VoterEligibility()