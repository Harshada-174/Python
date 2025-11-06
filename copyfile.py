

# Open source file (sample.txt) in read mode
with open("sample.txt", "r") as source:
    
    # Read all content
    data = source.read()

# Open destination file (copy.txt) in write mode
with open("copy.txt", "w") as destination:
    destination.write(data)

print(data)
print("File copied successfully! Check copy.txt")
