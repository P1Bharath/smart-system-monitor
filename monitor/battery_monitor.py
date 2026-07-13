import psutil


class BatteryMonitor:

    def get_battery(self):

        battery = psutil.sensors_battery()

        if battery is None:
            return -1

        return battery.percent