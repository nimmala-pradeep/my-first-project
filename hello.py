n=int(input("enter how many terms: "))
if n <= 0:
  print("please enter a positive interger ")
else:
  a,b, count = 0, 1, 0
  while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
  print()
