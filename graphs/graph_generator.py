import matplotlib.pyplot as plt


class GraphGenerator:

    def cpu_graph(self, timestamps, cpu):

        plt.figure(figsize=(8,4))

        plt.plot(timestamps, cpu)

        plt.title("CPU Usage")

        plt.xlabel("Time")

        plt.ylabel("CPU %")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig("graphs/cpu_usage.png")

        plt.close()