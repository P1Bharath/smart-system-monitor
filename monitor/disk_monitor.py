import psutil


class DiskMonitor:

    def get_disk_usage(self):

        disk = psutil.disk_usage("/")

        return disk.percent