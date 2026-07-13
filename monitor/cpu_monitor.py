import psutil


class CPUMonitor:

    def get_cpu_usage(self):
        """
        Returns CPU usage percentage.
        """
        return psutil.cpu_percent(interval=1)