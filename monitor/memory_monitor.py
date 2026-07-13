import psutil


class MemoryMonitor:

    def get_memory_usage(self):

        memory = psutil.virtual_memory()

        return memory.percent