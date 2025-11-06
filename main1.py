from filehandling. fileread filewrite import merge_three_files

# User input
file1 = input("Enter first file name: ")
file2 = input("Enter second file name: ")
file3 = input("Enter third file name: ")
outfile = input("Enter output file name: ")

# Call function
merge_three_files(file1, file2, file3, outfile)

print(f" Contents of {file1}, {file2}, and {file3} merged into {outfile}")
