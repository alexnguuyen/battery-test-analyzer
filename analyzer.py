"""
Notes before I start:
- sys.argv[0] contains the script name.
- sys.argv[1] contains the CSV filename.
- sys.exit() terminates the program if the arguments are invalid.
- .endswith() can check whether a filename has the correct extension.

"""

# Import sys
import sys

# Check whether the user provided exactly one additional argument
if not len(sys.argv) == 2:
     # Exit with "Invalid usage"
        sys.exit("Invalid usage")

# Store the provided filename in a variable called fileName
fileName = sys.argv[1]

# Check whether fileName ends with ".csv"
if not fileName.endswith(".csv"):
     # Exit with "Invalid usage"
    sys.exit("Invalid usage")

# Print the accepted filename temporarily for testing
print(fileName)