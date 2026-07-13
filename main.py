import configparser
import time

from datetime import datetime

from utils.logger import setup_logger
from database.db import Database

from monitor.cpu_monitor import CPUMonitor
from monitor.memory_monitor import MemoryMonitor
from monitor.disk_monitor import DiskMonitor
from monitor.battery_monitor import BatteryMonitor

from alerts.console_alert import ConsoleAlert


config = configparser.ConfigParser()
config.read("config/config.ini")

interval = int(config["MONITOR"]["interval"])

cpu_limit = float(config["THRESHOLD"]["cpu_limit"])

db_name = config["DATABASE"]["db_name"]

log_file = config["LOGGING"]["log_file"]

logger = setup_logger(log_file)

database = Database(db_name)

database.create_table()

cpu_monitor = CPUMonitor()

memory_monitor = MemoryMonitor()

disk_monitor = DiskMonitor()

battery_monitor = BatteryMonitor()

print("Smart System Monitor Started...\n")

while True:

    cpu = cpu_monitor.get_cpu_usage()

    memory = memory_monitor.get_memory_usage()

    disk = disk_monitor.get_disk_usage()

    battery = battery_monitor.get_battery()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("---------------------------------------")

    print("Time :", timestamp)

    print(f"CPU      : {cpu}%")

    print(f"Memory   : {memory}%")

    print(f"Disk     : {disk}%")

    print(f"Battery  : {battery}%")

    database.insert_data(
        timestamp,
        cpu,
        memory,
        disk,
        battery
    )

    logger.info(
        f"CPU={cpu} "
        f"RAM={memory} "
        f"DISK={disk} "
        f"BATTERY={battery}"
    )

    ConsoleAlert.cpu_alert(cpu, cpu_limit)

    time.sleep(interval)