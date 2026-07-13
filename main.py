import configparser
from datetime import datetime

from utils.logger import setup_logger
from database.db import Database
from monitor.cpu_monitor import CPUMonitor


config = configparser.ConfigParser()
config.read("config/config.ini")


interval = int(config["MONITOR"]["interval"])

db_name = config["DATABASE"]["db_name"]

log_file = config["LOGGING"]["log_file"]


logger = setup_logger(log_file)

logger.info("Application Started")


database = Database(db_name)

database.create_table()


cpu = CPUMonitor()

cpu_usage = cpu.get_cpu_usage()


print(f"Current CPU Usage : {cpu_usage}%")

logger.info(f"CPU Usage : {cpu_usage}")


timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

database.insert_cpu(timestamp, cpu_usage)

database.close()

print("CPU data stored successfully.")