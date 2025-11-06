#for j in range(3):
#for i in range(3):
#     print(chr(65+j),end="")
# print()

# for i in range(3):
#   print(chr(65+i)*3)
#   print()

# for j in range(3):
#    for i in range(3):
#      print(chr(65+i),end=" ")
# print()

# for i in range(3):
#     for j in range(i+1):
#         print(chr(65+j),end="")
#         print()

# for j in range(3):
#   for i in range(3):
#     print(chr(ch),end=" ")
#     ch=ch+1
# print()

# s=3
# for i in range(1,5):
#    for j in range(s):
#      print(" ",end="")
#    for k in range(i):
#      print("*",end=" ")
# print()
# s=s-1

# s=0
# c=4

# for i in range(1,5):
#     for j in range(s):
#         print(" ",end="")
#     for k in range(c):
#         print("*",end=" ")
# print()
# s=s+1
# c=c-1

# Exception Handling 
# try:
#    num=int(input("Enter no:"))

#    result=10/num
#    print(f"Result is:{result}")
# except (ZeroDivisionError,ValueError):
#    print("Error: you can't divide by 0 \n value error please solve")

# # except ValueError:
# #    print("value error please solve")

# finally:
#    print("Example complete")

try:
   num=int(input("Enter no:"))

   result=10/num
   print(f"Result is:{result}")
except Exception:
   print("Invalid Input")
else:
   print("No Exception")
finally:
   print("Remaining code")
   