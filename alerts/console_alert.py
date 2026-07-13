class ConsoleAlert:

    @staticmethod
    def cpu_alert(cpu, limit):

        if cpu >= limit:

            print()

            print("=" * 50)

            print("WARNING")

            print(f"CPU Usage High : {cpu}%")

            print("=" * 50)

            print()