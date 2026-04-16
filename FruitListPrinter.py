def Fruit_List():
    fruits=[]
    n = int(input("How many fruits you want ? "))
    for i in range(n):
        fruit = input("Enter fruit name: ")
        fruits.append(fruit)

    print("\nFruit List:")
    for f in fruits:
        print(f)

Fruit_List()