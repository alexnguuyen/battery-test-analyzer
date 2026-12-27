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

# Define a function called calculateMinMax
def calculateMinMax(telemetry):

    # Create an empty list to store voltage readings
    voltageReadings = []

    # Loop through every measurement in telemetry
    for i in telemetry:

        # Extract the voltage from the measurement
        voltage = i["voltage"]

        # Add the voltage to the list
        voltageReadings.append(voltage)

    # Find the minimum voltage in the list
    minVoltage = min(voltageReadings)

    # Find the maximum voltage in the list
    maxVoltage = max(voltageReadings)

    # Return both values
    return minVoltage, maxVoltage

# Call the function and store both returned values

minVoltage, maxVoltage = calculateMinMax(telemetry)

# Print the minimum voltage to two decimal places
print(f"Minimum voltage: {minVoltage:.2f}V")

# Print the maximum voltage to two decimal places
print(f"Minimum voltage: {maxVoltage:.2f}V")

# Define a function called calculateVoltageDrop that accepts telemetry
def calculateVoltageDrop(telemetry):
    
     # Extract the voltage from the first measurement
     firstVoltage = telemetry[0]["voltage"]

     # Extract the voltage from the last measurement
     lastVoltage = telemetry[-1]["voltage"]

     # Subtract the final voltage from the initial voltage
     voltageDrop = firstVoltage - lastVoltage

    # Return the voltage drop
     return voltageDrop

# Call the function
voltageDrop = calculateVoltageDrop(telemetry)

# Print the voltage drop to two decimal places with units
print(f"Voltage drop: {voltageDrop:.2f}V")

# Define a function called calculateTemperatureStats that accepts telemetry
def calculateTemperatureStats(telemetry):

    # Create an empty list to store temperature readings
    temperatureReadings = []
    totalTemp = 0
    # Loop through every measurement in telemetry
    for measurement in telemetry:

        # Extract the temperature from the measurement
        temperature = measurement["temperature"]
        totalTemp += temperature
        # Add the temperature to the list
        temperatureReadings.append(temperature)

    # Calculate the average temperature
    avgTemp = totalTemp / len(temperatureReadings)

    # Find the minimum temperature
    minTemp = min(temperatureReadings)

    # Find the maximum temperature
    maxTemp = max(temperatureReadings)

    # Return all three values
    return avgTemp, minTemp, maxTemp

# Call the function and unpack the three returned values
avgTemp, minTemp, maxTemp = calculateTemperatureStats(telemetry)

# Print the average temperature to two decimal places with units
print(f"Average temperature: {avgTemp:.2f} C")

# Print the minimum temperature to two decimal places with units
print(f"Minimum temperature: {minTemp:.2f} C")

# Print the maximum temperature to two decimal places with units
print(f"Maxiumum temperature: {maxTemp:.2f} C")

""" Telemetry print example (lines of dicts):
[
    {"timestamp": 0, "voltage": 4.20, "current": 0.50, "temperature": 25.0},
    {"timestamp": 1, "voltage": 4.15, "current": 0.52, "temperature": 25.5},
    {"timestamp": 2, "voltage": 4.10, "current": 0.48, "temperature": 26.0}
]
"""

# Define a function called calculateCurrentStats that accepts telemetry
def calculateCurrentStats(telementry):

    # Create an empty list to store current readings
    currentReadings = []
    totalCurrent = 0
    # Loop through every measurement in telemetry
    for measurement in telemetry:

        # Extract the current from the measurement
        current = measurement["current"]
        totalCurrent += current

        # Add the current to the list
        currentReadings.append(current)

    # Calculate the average current
    avgCurrent = totalCurrent / len(currentReadings)

    # Find the minimum current
    minCurrent = min(currentReadings)

    # Find the maximum current
    maxCurrent = max(currentReadings)

    # Return all three values
    return avgCurrent, minCurrent, maxCurrent

# Call the function and unpack the three returned values
avgCurrent, minCurrent, maxCurrent = calculateCurrentStats(telemetry)

# Print the average current to two decimal places with units
print(f"Average current: {avgCurrent:.2f} A")

# Print the minimum current to two decimal places with units
print(f"Miniumum current: {minCurrent:.2f} A")

# Print the maximum current to two decimal places with units
print(f"Maximum current: {maxCurrent:.2f} A")