import sys
if len(sys.argv) > 1:
    name = sys.argv[1]
else:
  
    name = input("Enter a string: ")

if name == name[::-1]:
    print(f"{name} is a palindrome")
else:
    print(f"{name} is not a palindrome")
