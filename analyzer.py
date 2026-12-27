"""
Notes before I start:
- sys.argv[0] contains the script name.
- sys.argv[1] contains the CSV filename.
- sys.exit() terminates the program if the arguments are invalid.
- .endswith() can check whether a filename has the correct extension.

"""

# Import sys, csv, math
import sys
import csv
import math

def main():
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

     telemetry, invalidRows = loadTelemetry(fileName)
     print(f"Total discarded measurements: {invalidRows} ")

     results = analyzeTelemetry(telemetry, invalidRows)
     print(results)

     # Call the function and store the returned list
     timestampAnomalies = detectTimestampAnomalies(telemetry)

     if timestampAnomalies:
          sys.exit("Error: Timestamps are invalid")

     # Print the total number of timestamp anomalies detected
     print(f"Total number of timestamp anomalies detected: {len(timestampAnomalies)}")

     avgResult, minVoltage, maxVoltage = calculateStats(telemetry, "voltage")
     print(f"Average voltage: {avgResult:.2f}V")

     # Print the minimum voltage to two decimal places
     print(f"Minimum voltage: {minVoltage:.2f}V")

     # Print the maximum voltage to two decimal places
     print(f"Maximum voltage: {maxVoltage:.2f}V")


     # Call the function
     voltageDrop = calculateVoltageDrop(telemetry)

     # Print the voltage drop to two decimal places with units
     print(f"Voltage drop: {voltageDrop:.2f}V")

     # Call the function and unpack the three returned values
     avgTemp, minTemp, maxTemp = calculateStats(telemetry, "temperature")

     # Print the average temperature to two decimal places with units
     print(f"Average temperature: {avgTemp:.2f} C")

     # Print the minimum temperature to two decimal places with units
     print(f"Minimum temperature: {minTemp:.2f} C")

     # Print the maximum temperature to two decimal places with units
     print(f"Maxiumum temperature: {maxTemp:.2f} C")

     # Call the function and unpack the three returned values
     avgCurrent, minCurrent, maxCurrent = calculateStats(telemetry, "current")

     # Print the average current to two decimal places with units
     print(f"Average current: {avgCurrent:.2f} A")

     # Print the minimum current to two decimal places with units
     print(f"Miniumum current: {minCurrent:.2f} A")

     # Print the maximum current to two decimal places with units
     print(f"Maximum current: {maxCurrent:.2f} A")

     # Call the function and unpack the returned values
     avgPower, minPower, maxPower = calculatePowerStats(telemetry)

     # Print the average power to two decimal places in watts
     print(f"Average power: {avgPower:.2f} W")

     # Print the minimum power to two decimal places in watts
     print(f"Minimum power: {minPower:.2f} W")

     # Print the maximum power to two decimal places in watts
     print(f"Maximum power: {maxPower:.2f} W")

     # Call the function and unpack both returned values
     timeSeconds, timeHours = calculateTestDuration(telemetry)

     # Print the test duration in seconds
     print(f"Test Duration (Seconds): {timeSeconds}")

     # Print the test duration in hours to four decimal places
     print(f"Test Duration (Hours): {timeHours:.4f}")

     # Call the function
     totalCapacitymAh = calculateCapacity(telemetry)

     # Print the discharge capacity to two decimal places with units
     print(f"Discharge capacity: {totalCapacitymAh:.2f} mAh")


     # Call the function
     totalEnergy = calculateEnergy(telemetry)

     # Print the energy delivered to four decimal places with Wh units
     print(f"Total energy: {totalEnergy:.4f} Wh")

     # Call the function and store the returned list
     voltageAnomalies = detectVoltageAnomalies(telemetry)

     # Print the total number of voltage anomalies detected
     print(f"Total Voltage Anomalies Detected: {len(voltageAnomalies)}")
          
     # Call the function and store the returned list
     temperatureAnomalies = detectTemperatureAnomalies(telemetry)

     # Print the total number of temperature anomalies detected
     print(f"Total number of temperature anomalies detected: {len(temperatureAnomalies)}")

     # Call the function
     trendAnomalies = detectVoltageTrendAnomalies(telemetry)

     # Print the total number of voltage trend anomalies detected
     print(f"Total number of voltage trend anomalies detected: {len(trendAnomalies)}")

     # Call the function with all four anomaly lists
     testStatus = determineTestStatus(voltageAnomalies, temperatureAnomalies, timestampAnomalies, trendAnomalies, invalidRows)

     # Store the returned test status

     # Print the overall battery test status
     print(f"Overall battery test status: {testStatus}")

     if invalidRows > 0:
          print("Warning: Capacity and energy are estimates due to missing measurements.")


#for measurement in telemetry:
    # print(f"{measurement}\n")

def analyzeTelemetry(telemetry, invalidRows):
     avgVoltage, minVoltage, maxVoltage = calculateStats(telemetry, "voltage")

     voltageDrop = calculateVoltageDrop(telemetry)
     avgTemp, minTemp, maxTemp = calculateStats(telemetry, "temperature")
     avgCurrent, minCurrent, maxCurrent = calculateStats(telemetry, "current")
     avgPower, minPower, maxPower = calculatePowerStats(telemetry)
     timeSeconds, timeHours = calculateTestDuration(telemetry)
     totalCapacitymAh = calculateCapacity(telemetry)
     totalEnergy= calculateEnergy(telemetry)

     results = {
          "voltage": {
               "average": avgVoltage,
               "minimum": minVoltage,
               "maximum": maxVoltage,
               "drop": voltageDrop
          },
          "temperature": {
               "average": avgTemp,
               "minimum": minTemp,
               "maximum": maxTemp
          },
          "current": {
               "average": avgCurrent,
               "minimum": minCurrent,
               "maximum": maxCurrent
          },
          "power": {
               "average": avgPower,
               "minimum": minPower,
               "maximum": maxPower
          },
          "performance": {
               "durationSeconds": timeSeconds,
               "durationHours": timeHours,
               "capacitymAh": totalCapacitymAh,
               "energyWh": totalEnergy
          },
     }

     return results
     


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


# Define a function called detectVoltageAnomalies that accepts telemetry
def detectVoltageAnomalies(telemetry):
     # Define minimum and maximum voltage thresholds
     minVoltThreshold = 3.00
     maxVoltageThreshold = 4.20


     # Create an empty list to store voltage anomalies
     voltageAnomalies = []

     # Loop through every measurement in telemetry
     for i in telemetry:
          # Extract the timestamp and voltage
          timestamp = i["timestamp"]
          voltage = i["voltage"]

          # If the voltage is below the minimum threshold
          if voltage < minVoltThreshold or  voltage > maxVoltageThreshold:
               # Create a dictionary containing the timestamp and voltage
               anomaliesDict = {
                    "timestamp": timestamp,
                    "voltage": voltage
               }  

               # Add the dictionary to the anomalies list
               voltageAnomalies.append(anomaliesDict)

     # Return the anomalies list
     return voltageAnomalies


# Define a function called detectTemperatureAnomalies that accepts telemetry
def detectTemperatureAnomalies(telemetry):

     # Define minimum and maximum temperature thresholds
     minTemperatureThreshold = 0
     maxTemperatureThreshold = 45

     # Create an empty list to store temperature anomalies
     temperatureAnomalies = []

     # Loop through every measurement in telemetry
     for i in telemetry:

          # Extract the timestamp and temperature
          timestamp = i["timestamp"]
          temperature = i["temperature"]


          # If the temperature is outside the allowed thresholds
          if temperature < minTemperatureThreshold or temperature > maxTemperatureThreshold:

               # Create a dictionary containing the timestamp and temperature
               tempAnomaliesDict = {
                    "timestamp": timestamp,
                    "temperature": temperature
               }

               # Add the dictionary to the anomalies list
               temperatureAnomalies.append(tempAnomaliesDict)

     # Return the anomalies list
     return temperatureAnomalies

# Define a function called detectTimestampAnomalies that accepts telemetry
def detectTimestampAnomalies(telemetry):

    # Create an empty list to store timestamp anomalies
    timestampAnomalies = []

    # Loop through measurement indexes starting at index 1
    for i in range(1, len(telemetry)):

        # Extract the previous timestamp
        prevTimestamp = telemetry[i - 1]["timestamp"]

        # Extract the current timestamp
        currentTimestamp = telemetry[i]["timestamp"]

        # If the current timestamp is less than or equal to the previous timestamp
        if currentTimestamp <= prevTimestamp:

            # Create a dictionary containing both timestamps
            timestampDict = {
                 "prevTimestamp": prevTimestamp,
                 "currentTimestamp": currentTimestamp
            }

            # Add the dictionary to the anomalies list
            timestampAnomalies.append(timestampDict)

    # Return the anomalies list
    return timestampAnomalies



# Define a function called detectVoltageTrendAnomalies that accepts telemetry
def detectVoltageTrendAnomalies(telemetry):

     # Define an allowable voltage increase of 0.10 V
     allowableVoltageIncrease = 0.10

     # Create an empty list to store trend anomalies
     trendAnomalies = []

     # Loop through measurement indexes starting at index 1
     for i in range(1, len(telemetry)):

          # Extract the previous voltage
          prevVoltage = telemetry[i - 1]["voltage"]

          # Extract the current voltage
          currentVoltage = telemetry[i]["voltage"]

          # Extract the current timestamp
          currentTimestamp = telemetry[i]["timestamp"]

          # Calculate the voltage increase
          voltageIncrease = currentVoltage - prevVoltage

          # If the voltage increase exceeds the allowable threshold
          # math.isclose(firstNum, secondNum) returns true/false bascially
          if voltageIncrease > allowableVoltageIncrease and math.isclose(voltageIncrease, allowableVoltageIncrease) == False:

               # Create a dictionary containing the timestamp,
               # previous voltage, current voltage, and voltage increase
               voltageIncreaseDict = {
                    "timestamp": currentTimestamp,
                    "prevVoltage": prevVoltage,
                    "currentVoltage": currentVoltage,
                    "voltageIncrease": voltageIncrease
               }

               # Append the dictionary to the anomalies list
               trendAnomalies.append(voltageIncreaseDict)

     # Return the anomalies list
     return trendAnomalies

# Define a function called determineTestStatus that accepts
# voltageAnomalies, temperatureAnomalies, timestampAnomalies, and trendAnomalies
def determineTestStatus(voltageAnomalies, temperatureAnomalies, timestampAnomalies, trendAnomalies, invalidRows = 0):

    # If any voltage, temperature, or timestamp anomalies exist
    if voltageAnomalies or temperatureAnomalies or timestampAnomalies:

        # Return "FAIL"
        return "FAIL"

    # Otherwise, if any voltage trend anomalies exist
    elif trendAnomalies or invalidRows > 0:

        # Return "WARNING"
        return "WARNING"

    # Otherwise
    else:

        # Return "PASS"
        return "PASS"

# Define a function called loadTelemetry that accepts fileName
def loadTelemetry(fileName):
     # Open the provided CSV file using automatic file management

     telemetry = []
     invalidRows = 0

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

                         # checks for non finite values: "nan" not a number and "inf" infinity
                         if math.isfinite(voltage) == False or math.isfinite(current) == False or math.isfinite(temperature) == False:
                              raise ValueError 

                         measurement = {}
                         measurement.update({"timestamp": timestamp, "voltage": voltage, "current": current, "temperature": temperature})

                         telemetry.append(measurement)

                    except (ValueError, TypeError):
                         invalidRows += 1
                         print("Warning: Invalid Measurement")
                         continue

               if len(telemetry) < 2:
                    sys.exit("Error: At least two valid measurements are required")
                         

     except FileNotFoundError:
          sys.exit("Error: File not found")

     return telemetry, invalidRows


# Define calculateStats that accepts telemetry and key
def calculateStats(telemetry, key):

    # Create an empty list for readings
    readings = []

    # Loop through every measurement
    for i in telemetry:

        # Retrieve the value using the provided key
        value = i[key]

        # Append the value to the readings list
        readings.append(value)

    # Calculate the average
    avgStat = sum(readings) / len(readings)

    # Calculate the minimum
    minStat = min(readings)

    # Calculate the maximum
    maxStat = max(readings)

    # Return all three values
    return avgStat, minStat, maxStat

if __name__ == "__main__":
    main()