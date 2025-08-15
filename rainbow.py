''' IMPORT STANDARD LIBRARIES '''
import itertools
import hashlib
import pickle
import time

''' IMPORT 3RD PARTY LIBRARIES '''
from prettytable import PrettyTable

print("CYBV 312 Assignment 5 -- DJ McAmis\n")

# Start time for creating the rainbow table
start_time = time.time()

rainbowTable = {}

print("Creating Simple Rainbow Table")
for variations in range(4, 8):
    for pwTuple in itertools.product("abc123&", repeat=variations):
        pw = "".join(pwTuple)
        md5Hash = hashlib.md5()
        pw_bytes = bytes(pw, 'ascii')
        md5Hash.update(pw_bytes)
        md5Digest = md5Hash.hexdigest()
        rainbowTable[md5Digest] = pw_bytes

# End time for creating the rainbow table
end_time = time.time()

# Calculate the time taken to create the rainbow table
elapsed_time = end_time - start_time

# Print the Rainbow Size
print("Rainbow Size:", len(rainbowTable))
print(f"Elapsed Time: {elapsed_time:.2f} seconds")

# Open the destination file (write binary)
with open('./rainbow.db', 'wb') as pickleFileWrite:
    # Serialize the rainbow table and dump to file
    print("Serializing Rainbow Table:")
    pickle.dump(rainbowTable, pickleFileWrite)

# Open the pickle file (read binary)
with open('./rainbow.db', 'rb') as pickleFileRead:
    # Load the serialized data into a dictionary
    print("\nLoading the pickled Rainbow Table\n")
    retrievedTable = pickle.load(pickleFileRead)

# Print the first 5 and last 5 entries from the retrieved rainbow table
retrievedItems = list(retrievedTable.items())

# Creating pretty table for the first 5 entries

firstFive = PrettyTable(["MD5 Hash", "Password"])
for hashValue, pwValue in retrievedItems[:5]:
    firstFive.add_row([hashValue, pwValue.decode('ascii')])

# Creating pretty table for the last 5 entries

lastFive = PrettyTable(["MD5 Hash", "Password"])
for hashValue, pwValue in retrievedItems[-5:]:
    lastFive.add_row([hashValue, pwValue.decode('ascii')])

# Displaying the tables
print("\nFirst 5 entries of the Retrieved Rainbow Table:")
print(firstFive)
print("...")
print("\nLast 5 entries of the Retrieved Rainbow Table:")
print(lastFive)

print("\nEnd of Script")