"""
sample data
telemetry = [
    {"voltage": 3.0},
    {"voltage": 3.5},
    {"voltage": 4.0}
]
"""

# Import calculateStats from analyzer
import pytest
import json
from analyzer import calculateStats
from analyzer import calculateVoltageDrop
from analyzer import calculateTestDuration
from analyzer import calculatePowerStats
from analyzer import calculateCapacity
from analyzer import calculateEnergy
from analyzer import detectVoltageAnomalies
from analyzer import detectTemperatureAnomalies
from analyzer import detectTimestampAnomalies
from analyzer import detectVoltageTrendAnomalies
from analyzer import determineTestStatus
from analyzer import analyzeTelemetry
from analyzer import exportReport

# Define a test function called test_calculateStats
def test_calculateStats():

    # Create the sample telemetry list
    telemetry = [
    {"voltage": 3.0},
    {"voltage": 3.5},
    {"voltage": 4.0}
    ]

    # Call calculateStats with telemetry and the voltage key
    # Unpack the three returned values
    avgVoltage, minVoltage, maxVoltage = calculateStats(telemetry, "voltage")

    # Assert that the average equals 3.5
    assert avgVoltage == 3.5

    # Assert that the minimum equals 3.0
    assert minVoltage == 3.0

    # Assert that the maximum equals 4.0
    assert maxVoltage == 4.0

# Define test_calculateVoltageDrop
def test_calculateVoltageDrop():

    # Create the sample telemetry
    telemetry = [
    {"voltage": 4.2},
    {"voltage": 3.9},
    {"voltage": 3.7}
    ]

    # Call calculateVoltageDrop
    voltageDrop = calculateVoltageDrop(telemetry)

    # Assert that the result equals 0.5
    assert voltageDrop == 0.5


# Define test_calculateTestDuration
def test_calculateTestDuration():

    # Create the sample telemetry
    telemetry = [
    {"timestamp": 0},
    {"timestamp": 1800},
    {"timestamp": 3600}
    ]

    # Call calculateTestDuration and unpack both results
    timeSeconds, timeHours = calculateTestDuration(telemetry)

    # Assert that duration in seconds equals 3600
    assert timeSeconds == 3600

    # Assert that duration in hours equals 1
    assert timeHours == 1

# Define a test function called test_calculatePowerStats
def test_calculatePowerStats():

    # Create the sample telemetry list
    telemetry = [
    {"voltage": 4.0, "current": 0.5},
    {"voltage": 3.8, "current": 0.5},
    {"voltage": 3.6, "current": 0.5}
    ]

    # Call calculatePowerStats
    # Unpack the average, minimum, and maximum power

    avgPower, minPower, maxPower = calculatePowerStats(telemetry)

    # Assert that the average equals 1.9
    assert avgPower == pytest.approx(1.9)

    # Assert that the minimum equals 1.8
    assert minPower == 1.8

    # Assert that the maximum equals 2.0
    assert maxPower == 2.0


# Define a test function called test_calculateCapacity
def test_calculateCapacity():

    # Create the sample telemetry list
    telemetry = [
    {"timestamp": 0, "current": 0.5},
    {"timestamp": 1800, "current": 0.5},
    {"timestamp": 3600, "current": 0.5}
    ]

    # Call calculateCapacity and store the returned capacity
    totalCapacitymAh = calculateCapacity(telemetry)

    # Assert that the capacity equals 500
    assert totalCapacitymAh == 500


# Define a test function called test_calculateEnergy
def test_calculateEnergy():

    # Create the sample telemetry list
    telemetry = [
    {"timestamp": 0, "voltage": 4.0, "current": 0.5},
    {"timestamp": 1800, "voltage": 4.0, "current": 0.5},
    {"timestamp": 3600, "voltage": 4.0, "current": 0.5}
    ]

    # Call calculateEnergy and store the returned energy
    totalEnergy = calculateEnergy(telemetry)

    # Assert that the energy equals 2.0
    assert totalEnergy == 2.0


# Define a test function called test_detectVoltageAnomalies
def test_detectVoltageAnomalies():

    # Create the sample telemetry list
    telemetry = [
    {"timestamp": 0, "voltage": 2.9},
    {"timestamp": 10, "voltage": 3.0},
    {"timestamp": 20, "voltage": 3.7},
    {"timestamp": 30, "voltage": 4.2},
    {"timestamp": 40, "voltage": 4.3}
    ]

    # Call detectVoltageAnomalies and store the returned list
    voltageAnomalies = detectVoltageAnomalies(telemetry)

    # Assert that exactly two anomalies were detected
    assert len(voltageAnomalies) == 2

    # Assert that the first anomaly's voltage equals 2.9
    assert voltageAnomalies[0]["voltage"] == 2.9

    # Assert that the second anomaly's voltage equals 4.3
    assert voltageAnomalies[1]["voltage"] == 4.3


def test_detectTemperatureAnomalies():

    telemetry = [
    {"timestamp": 0, "temperature": -1.0},
    {"timestamp": 10, "temperature": 0.0},
    {"timestamp": 20, "temperature": 25.0},
    {"timestamp": 30, "temperature": 45.0},
    {"timestamp": 40, "temperature": 46.0}
    ]

    temperatureAnomalies = detectTemperatureAnomalies(telemetry)

    assert len(temperatureAnomalies) == 2

    assert temperatureAnomalies[0]["temperature"] == -1.0

    assert temperatureAnomalies[1]["temperature"] == 46.0

def test_TimestampAnomalies():
    
    telemetry = [
    {"timestamp": 0},
    {"timestamp": 10},
    {"timestamp": 10},
    {"timestamp": 5},
    {"timestamp": 20}
    ]

    timestampAnomalies = detectTimestampAnomalies(telemetry)

    """ returned:
                timestampDict = {
                 "prevTimestamp": prevTimestamp,
                 "currentTimestamp": currentTimestamp
            }
    """
    assert len(timestampAnomalies) == 2
 
    assert timestampAnomalies[0]["prevTimestamp"] == 10
    assert timestampAnomalies[0]["currentTimestamp"] == 10

     
    assert timestampAnomalies[1]["prevTimestamp"] == 10
    assert timestampAnomalies[1]["currentTimestamp"] == 5

def test_detectVoltageTrendAnomalies():

    telemetry = [
    {"timestamp": 0, "voltage": 4.0},
    {"timestamp": 10, "voltage": 3.9},
    {"timestamp": 20, "voltage": 3.95},
    {"timestamp": 30, "voltage": 4.15},
    {"timestamp": 40, "voltage": 4.0}
    ]

    """ reference:
                   voltageIncreaseDict = {
                    "timestamp": currentTimestamp,
                    "prevVoltage": prevVoltage,
                    "currentVoltage": currentVoltage,
                    "voltageIncrease": voltageIncrease
               }

    """

    trendAnomalies = detectVoltageTrendAnomalies(telemetry)

    assert len(trendAnomalies) == 1

    assert trendAnomalies[0]["timestamp"] == 30
    assert trendAnomalies[0]["prevVoltage"] == 3.95
    assert trendAnomalies[0]["currentVoltage"] == 4.15
    assert trendAnomalies[0]["voltageIncrease"] == pytest.approx(0.20)

def test_determineTestStatus():
    # [Voltage], [Temperature], [Timestamp], [Trend], [invalidRows]
    assert determineTestStatus([], [], [], []) == "PASS"
    assert determineTestStatus([], [], [], ["Test"]) == "WARNING"
    assert determineTestStatus(["Test"], [], [], []) == "FAIL"
    assert determineTestStatus([], ["Test"], [], []) == "FAIL"
    assert determineTestStatus([], [], ["Test"], []) == "FAIL"
    assert determineTestStatus(["Test"], [], [], ["Test"]) == "FAIL"
    assert determineTestStatus([], [], [], [], 0) == "PASS"
    assert determineTestStatus([], [], [], [], 3) == "WARNING"
    assert determineTestStatus(["Test"], [], [], [], 3) == "FAIL"
    
# non finite values: "nan" (not a number) "inf" (infinity)

def test_voltageTrendBoundary():

    telemetry = [
    {"timestamp": 0, "voltage": 3.7},
    {"timestamp": 10, "voltage": 3.8},
    {"timestamp": 20, "voltage": 3.9},
    {"timestamp": 30, "voltage": 4.01}
    ]

    """ reference:
                   voltageIncreaseDict = {
                    "timestamp": currentTimestamp,
                    "prevVoltage": prevVoltage,
                    "currentVoltage": currentVoltage,
                    "voltageIncrease": voltageIncrease
               }
    """

    trendAnomalies = detectVoltageTrendAnomalies(telemetry)

    assert len(trendAnomalies) == 1

    assert trendAnomalies[0]["timestamp"] == 30

    assert trendAnomalies[0]["voltageIncrease"] == pytest.approx(0.11)


def test_analyzeTelmetry():
    
    telemetry = [
    {"timestamp": 0, "voltage": 4.0, "current": 0.5, "temperature": 25.0},
    {"timestamp": 3600, "voltage": 3.8, "current": 0.5, "temperature": 27.0}
    ]

    results = analyzeTelemetry(telemetry, 0)

    
    # Assert the average voltage
    assert results["voltage"]["average"] == pytest.approx(3.9)

    # Assert the average temperature
    assert results["temperature"]["average"] == pytest.approx(26.0)

    # Assert the discharge capacity
    assert results["performance"]["capacitymAh"] == 500

    # Assert the energy delivered
    assert results["performance"]["energyWh"] == pytest.approx(1.95)

    assert results["dataQuality"]["validMeasurements"] == 2

    assert results["dataQuality"]["discardedMeasurements"] == 0

    assert results["status"] == "PASS"

    """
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
          "anomalies": {
               "voltage": voltageAnomalies,
               "temperature": temperatureAnomalies,
               "timestamp": timestampAnomalies,
               "voltageTrend": trendAnomalies
          },
          "dataQuality": {
               "validMeasurements": len(telemetry),
               "discardedMeasurements": invalidRows
          },
          "status": testStatus
     }
    """


def test_exportReport(tmp_path):

    sampleResults = {
        "status": "PASS",
        "capacitymAh": 500
    }

    outputFile = tmp_path / "report.json"

    exportReport(sampleResults, outputFile)

    assert outputFile.exists()

    with open(outputFile, "r") as file:
        jsonData = json.load(file)

    assert jsonData ==  sampleResults