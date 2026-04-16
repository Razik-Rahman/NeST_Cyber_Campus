def Grade_Calculator():
    mark= int(input("Enter the mark:"))
    if mark>=90 and mark<100:
        print("Grade A")
    elif mark>=80 and mark<=89:
        print("Grade B")
    elif mark>=60 and mark<=79:
        print("Grade C")
    elif mark>=31 and mark<=59:
        print("Grade D")
    elif mark>=0 and mark<=30:
        print("Grade E")
    else:
        print("Error")

Grade_Calculator()
