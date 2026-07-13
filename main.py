import configparser
import time
from datetime import datetime

from utils.logger import setup_logger
from utils.thread_manager import ThreadManager

from database.db import Database

from monitor.cpu_monitor import CPUMonitor
from monitor.memory_monitor import MemoryMonitor
from monitor.disk_monitor import DiskMonitor
from monitor.battery_monitor import BatteryMonitor
from monitor.network_monitor import NetworkMonitor

from reports.report_generator import ReportGenerator

from alerts.console_alert import ConsoleAlert


# ---------------------------------------
# Read Configuration
# ---------------------------------------

config = configparser.ConfigParser()
config.read("config/config.ini")

interval = int(config["MONITOR"]["interval"])

cpu_limit = float(config["THRESHOLD"]["cpu_limit"])

db_name = config["DATABASE"]["db_name"]

log_file = config["LOGGING"]["log_file"]


# ---------------------------------------
# Initialize Logger
# ---------------------------------------

logger = setup_logger(log_file)

logger.info("Application Started")


# ---------------------------------------
# Initialize Database
# ---------------------------------------

database = Database(db_name)

database.create_table()


# ---------------------------------------
# Initialize Monitors
# ---------------------------------------

cpu_monitor = CPUMonitor()

memory_monitor = MemoryMonitor()

disk_monitor = DiskMonitor()

battery_monitor = BatteryMonitor()

network_monitor = NetworkMonitor()


# ---------------------------------------
# Initialize Report Generator
# ---------------------------------------

report = ReportGenerator()


# ---------------------------------------
# Monitor Function
# ---------------------------------------

def monitor_system():

    while True:

        cpu = cpu_monitor.get_cpu_usage()

        memory = memory_monitor.get_memory_usage()

        disk = disk_monitor.get_disk_usage()

        battery = battery_monitor.get_battery()

        network = network_monitor.get_network_usage()

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("\n------------------------------------")

        print(f"Time      : {timestamp}")

        print(f"CPU       : {cpu}%")

        print(f"Memory    : {memory}%")

        print(f"Disk      : {disk}%")

        print(f"Battery   : {battery}%")

        print(f"Sent MB   : {network['bytes_sent']}")

        print(f"Recv MB   : {network['bytes_received']}")

        database.insert_data(
            timestamp,
            cpu,
            memory,
            disk,
            battery,
            network["bytes_sent"],
            network["bytes_received"]
        )

        logger.info(
            f"CPU={cpu}, "
            f"RAM={memory}, "
            f"DISK={disk}, "
            f"BATTERY={battery}, "
            f"SENT={network['bytes_sent']}, "
            f"RECEIVED={network['bytes_received']}"
        )

        ConsoleAlert.cpu_alert(cpu, cpu_limit)

        time.sleep(interval)


# ---------------------------------------
# Report Function
# ---------------------------------------

def generate_reports():

    while True:

        cpu = cpu_monitor.get_cpu_usage()

        memory = memory_monitor.get_memory_usage()

        disk = disk_monitor.get_disk_usage()

        battery = battery_monitor.get_battery()

        network = network_monitor.get_network_usage()

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        report.write_report([
            timestamp,
            cpu,
            memory,
            disk,
            battery,
            network["bytes_sent"],
            network["bytes_received"]
        ])

        logger.info("CSV Report Updated")

        time.sleep(60)


# ---------------------------------------
# Main Program
# ---------------------------------------

if __name__ == "__main__":

    print("=" * 50)

    print(" SMART SYSTEM MONITOR STARTED ")

    print("=" * 50)

    ThreadManager.run(monitor_system)

    ThreadManager.run(generate_reports)

    while True:

        time.sleep(1)