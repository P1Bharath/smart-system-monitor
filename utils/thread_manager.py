import threading


class ThreadManager:

    @staticmethod
    def run(function):

        thread = threading.Thread(
            target=function,
            daemon=True
        )

        thread.start()

        return thread