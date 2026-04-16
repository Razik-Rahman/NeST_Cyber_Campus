def Armstrong():
   n= int(input("Enter the number:"))
   sum=0
   t = n
   while t>0:
      d = t % 10
      sum += d**3
      t //= 10
   if n == sum:
      print(n,"is an Armstrong number")
   else:
      print(n,"is not an Armstrong number")

Armstrong()