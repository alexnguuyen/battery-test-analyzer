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
    # Loop through every measurement in telemetry
    for measurement in telemetry:

        # Extract the temperature from the measurement
        temperature = measurement["temperature"]

        # Add the temperature to the list
        temperatureReadings.append(temperature)
    
    totalTemp = sum(temperatureReadings)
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

# Define a function called calculateCurrentStats that accepts telemetry
def calculateCurrentStats(telementry):

    # Create an empty list to store current readings
    currentReadings = []
    # Loop through every measurement in telemetry
    for measurement in telemetry:

        # Extract the current from the measurement
        current = measurement["current"]

        # Add the current to the list
        currentReadings.append(current)

    totalCurrent = sum(currentReadings) 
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

# P = V x I
# Power in watts (W)
# Voltage in volts (V)
# Current (I) in amps (A)

# Define a function called calculatePowerStats that accepts telemetry
def calculatePowerStats(telemetry):

     # Create an empty list to store power readings
     powerReadings = []
     # Loop through every measurement in telemetry
     for measurement in telemetry:

          # Extract the voltage
          voltage = measurement["voltage"]

          # Extract the current
          current = measurement["current"]

          # Calculate power by multiplying voltage and current
          power = voltage * current

          # Add the calculated power to the list
          powerReadings.append(power)

     totalPower = sum(powerReadings)
     # Calculate the average power of the recorded samples
     avgPower = totalPower / len(powerReadings)

     # Find the minimum power
     minPower = min(powerReadings)

     # Find the maximum power
     maxPower = max(powerReadings)

     # Return all three values
     return avgPower, minPower, maxPower

# Call the function and unpack the returned values
avgPower, minPower, maxPower = calculatePowerStats(telemetry)

# Print the average power to two decimal places in watts
print(f"Average power: {avgPower:.2f} W")

# Print the minimum power to two decimal places in watts
print(f"Minimum power: {minPower:.2f} W")

# Print the maximum power to two decimal places in watts
print(f"Maximum power: {maxPower:.2f} W")

""" Telemetry print example (lines of dicts):
[
    {"timestamp": 0, "voltage": 4.20, "current": 0.50, "temperature": 25.0},
    {"timestamp": 1, "voltage": 4.15, "current": 0.52, "temperature": 25.5},
    {"timestamp": 2, "voltage": 4.10, "current": 0.48, "temperature": 26.0}
]
"""
# total duration = total final - total initial
# 3600 secs in one hour

# Define a function called calculateTestDuration that accepts telemetry
def calculateTestDuration(telemetry):

     # Extract the timestamp from the first measurement
     firstTimestamp = telemetry[0]["timestamp"]

     # Extract the timestamp from the last measurement
     lastTimestamp = telemetry[-1]["timestamp"]

     # Calculate the elapsed time in seconds
     timeSeconds = lastTimestamp - firstTimestamp

     # Convert the elapsed time into hours
     timeHours = timeSeconds / 3600

     # Return both durations
     return timeSeconds, timeHours

# Call the function and unpack both returned values
timeSeconds, timeHours = calculateTestDuration(telemetry)

# Print the test duration in seconds
print(f"Test Duration (Seconds): {timeSeconds}")

# Print the test duration in hours to four decimal places
print(f"Test Duration (Hours): {timeHours:.4f}")

# Define a function called calculateCapacity that accepts telemetry
def calculateCapacity(telemetry):

    # Initialize total capacity in Ah to zero
    totalCapacity = 0

    # Loop through the measurement indexes, starting at index 1
    for i in range(1, len(telemetry)):

        # Retrieve the previous measurement
        previousTimestamp = telemetry[i-1]["timestamp"]

        # Retrieve the current measurement
        currentTimestap = telemetry[i]["timestamp"]

        # Calculate the time difference in seconds
        timeDifferenceSecs = currentTimestap - previousTimestamp

        # Convert the time difference into hours
        timeDifferenceHours = timeDifferenceSecs / 3600

        # Calculate the average current between the two measurements
        avgCurrent2 = (telemetry[i-1]["current"] + telemetry[i]["current"]) / 2

        # Multiply the average current by the interval duration in hours
        intervalCapacity = avgCurrent2 * timeDifferenceHours

        # Add the interval capacity to the total capacity
        totalCapacity += intervalCapacity

    # Convert the total capacity from Ah to mAh
    totalCapacitymAh = totalCapacity * 1000

    # Return the capacity in mAh
    return totalCapacitymAh

# Call the function
totalCapacitymAh = calculateCapacity(telemetry)

# Print the discharge capacity to two decimal places with units
print(f"Discharge capacity: {totalCapacitymAh:.2f} mAh")

# Define a function called calculateEnergy that accepts telemetry
def calculateEnergy(telemetry):

     # Initialize total energy to zero
     totalEnergy = 0

     # Loop through measurement indexes, starting at index 1
     for i in range(1, len(telemetry)):
          # Retrieve the previous measurement
          previousTimestamp = telemetry[i-1]["timestamp"]

          # Retrieve the current measurement
          currentTimestap = telemetry[i]["timestamp"]

          # Calculate the time difference in seconds
          timeDifferenceSecs = currentTimestap - previousTimestamp

          # P = V x I
          # Power in watts (W)
          # Voltage in volts (V)
          # Current (I) in amps (A)

          # Convert the time difference into hours
          timeDifferenceHours = timeDifferenceSecs / 3600

          # Calculate power at the previous measurement
          previousPower = telemetry[i - 1]["voltage"] * telemetry[i - 1]["current"]

          # Calculate power at the current measurement
          currentPower = telemetry[i]["voltage"] * telemetry[i]["current"]

          # Calculate the average of the two power values
          avgPower2 = (previousPower + currentPower) / 2

          # Multiply average power by the interval duration in hours
          intervalPower = avgPower2 * timeDifferenceHours

          # Add the interval energy to the total energy
          totalEnergy += intervalPower

     # Return the total energy in Wh
     return totalEnergy

# Call the function
totalEnergy = calculateEnergy(telemetry)

# Print the energy delivered to four decimal places with Wh units
print(f"Total energy: {totalEnergy:.4f} Wh")