from .fileread import read_file
from .filewrite import write_file

def merge_three_files(file1, file2, file3, outfile):
    # Read 3 files
    data1 = read_file(file1)
    data2 = read_file(file2)
    data3 = read_file(file3)

    # Merge and write into output file
    write_file(outfile, data1 + data2 + data3)
