import random
import time
import threading
from datetime import datetime

# ==========================================
# SMART INDUSTRIAL GAS SAFETY SYSTEM
# ==========================================

FACTORY_NAME = "SMART INDUSTRIAL GAS SAFETY SYSTEM"

WARNING_LEVEL = 20
DANGER_LEVEL = 40

TEST_INTERVAL = 120  # 2 minutes

# Simulated factory gas sensors
sensors = {
    "North": 0,
    "South": 0,
    "East": 0,
    "West": 0
}

emergency_triggered = False
stop_event = threading.Event()
emergency_lock = threading.Lock()


# ==========================================
# 1. GAS SENSOR DETECTION
# ==========================================

def detect_gas():

    for sensor in sensors:
        sensors[sensor] = random.randint(0, 50)


# ==========================================
# 2. DISPLAY SENSOR READINGS
# ==========================================

def display_readings():

    print("\n" + "=" * 55)
    print(FACTORY_NAME)
    print("Date and Time:", datetime.now())
    print("=" * 55)

    for name, value in sensors.items():
        print(f"{name} Sensor: {value} ppm (simulated)")


# ==========================================
# 3. EMERGENCY ALERT SYSTEM
# ==========================================

def emergency_services():

    print("\n" + "!" * 55)
    print("       !!! EMERGENCY ALERT !!!")
    print("!" * 55)

    print("Dangerous simulated gas reading detected!")

    print("\nEMERGENCY CONTACT NUMBERS (INDIA)")
    print("112 - National Emergency Response")
    print("108 - Ambulance (where available)")
    print("101 - Fire Service")

    print("\nACTION REQUIRED:")
    print("1. Notify factory safety personnel.")
    print("2. Activate approved warning sirens.")
    print("3. Alert nearby residents.")
    print("4. Contact emergency services.")
    print("5. Follow official evacuation instructions.")

    print("\nDo not enter contaminated areas.")
    print("!" * 55)


# ==========================================
# 4. CHECK GAS LEVELS
# ==========================================

def check_emergency():

    global emergency_triggered

    danger = any(
        value >= DANGER_LEVEL
        for value in sensors.values()
    )

    warning = any(
        value >= WARNING_LEVEL
        for value in sensors.values()
    )

    if danger:

        with emergency_lock:

            if not emergency_triggered:
                emergency_triggered = True
                emergency_services()

    elif warning:

        print("\nWARNING: Elevated simulated gas reading.")
        print("Check monitoring information.")

    else:

        print("\nSYSTEM STATUS: NORMAL")


# ==========================================
# 5. MANUAL EMERGENCY TEST
# ==========================================

def manual_emergency_test():

    print("\nMANUAL EMERGENCY TEST ACTIVATED")

    emergency_services()


# ==========================================
# 6. SENSOR MONITORING
# ==========================================

def monitor():

    print("\nSensor monitoring started.")

    while not stop_event.is_set():

        detect_gas()

        display_readings()

        check_emergency()

        print("\nNext simulation test in 2 minutes.")

        # Wait 120 seconds.
        # STOP command interrupts the waiting period.

        if stop_event.wait(TEST_INTERVAL):
            break

    print("\nSensor monitoring stopped.")


# ==========================================
# 7. STOP SYSTEM
# ==========================================

def stop_system():

    print("\n" + "=" * 55)
    print("STOP SYSTEM ACTIVATED")
    print("=" * 55)

    stop_event.set()

    print("Stopping sensor simulation...")
    print("Stopping monitoring process...")
    print("Simulation shutdown complete.")

    print("=" * 55)


# ==========================================
# 8. MAIN CONTROL SYSTEM
# ==========================================

def main():

    print("\n" + "=" * 55)
    print(FACTORY_NAME)
    print("=" * 55)

    print("System starting...")
    print("\nAVAILABLE COMMANDS")

    print("ENTER = No action")
    print("E     = Manual emergency test")
    print("S     = Stop system")

    print("\nMonitoring interval: 2 minutes")

    # Start monitoring in background
    monitor_thread = threading.Thread(target=monitor)

    monitor_thread.start()

    try:

        while monitor_thread.is_alive():

            command = input(
                "\nEnter command (E/S): "
            ).strip().upper()

            if command == "S":

                stop_system()
                break

            elif command == "E":

                manual_emergency_test()

            elif command == "":

                continue

            else:

                print("Invalid command. Enter E or S.")

    except KeyboardInterrupt:

        print("\nKeyboard interruption received.")
        stop_system()

    finally:

        stop_event.set()
        monitor_thread.join()

        print("\nPROGRAM TERMINATED SAFELY.")


# ==========================================
# 9. RUN PROGRAM
# ==========================================

if __name__ == "__main__":

    main()