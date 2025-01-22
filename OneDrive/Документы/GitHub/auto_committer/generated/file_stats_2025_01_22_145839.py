import os
f = input("File: ")
if os.path.exists(f):
    print("Size:", os.path.getsize(f), "bytes")
else:
    print("File not found.")
