"""
Notes before I start:
- sys.argv[0] contains the script name.
- sys.argv[1] contains the CSV filename.
- sys.exit() terminates the program if the arguments are invalid.
- .endswith() can check whether a filename has the correct extension.

"""

# Import sys
import sys

import csv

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

# Open the provided CSV file using automatic file management

telemetry = []

try:
     with open(fileName, "r") as file:
          # Creates a csv reader
          reader = csv.DictReader(file) 
          # Using DictReader instead of reader as the first row in the .csv will be dict keys

          requiredColumns = ["timestamp", "voltage", "current", "temperature"]
          columnNames = reader.fieldnames # all column names of reader

          if columnNames is None:
               sys.exit("Error: Empty CSV file")

          for header in requiredColumns:
               if header not in columnNames:
                    sys.exit(f"Missing required column: {header}")

          for row in reader:
               try:
                    timestamp = int(row["timestamp"])
                    voltage = float(row["voltage"])
                    current = float(row["current"])
                    temperature = float(row["temperature"])

                    measurement = {}
                    measurement.update({"timestamp": timestamp, "voltage": voltage, "current": current, "temperature": temperature})

                    telemetry.append(measurement)

               except (ValueError, TypeError):
                    print("Warning: Invalid Measurement")
                    continue

          if len(telemetry) == 0:
               sys.exit("Error: No valid measurements found")
                    

except FileNotFoundError:
     sys.exit("Error: File not found")

#for measurement in telemetry:
    # print(f"{measurement}\n")

def calculateAverage(telemetry):

     voltageTotal = 0

     for i in telemetry:
          voltage = i["voltage"]
          # print(i) (prints telemetry list)
          # print(f"1. {voltage}") prints voltage for every row just for me to ref
          voltageTotal += voltage

     averageVoltage = voltageTotal / len(telemetry)
     return averageVoltage

avgResult = calculateAverage(telemetry)
print(f"Average voltage: {avgResult:.2f}V")