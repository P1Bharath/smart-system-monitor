import logging
import os


def setup_logger(log_file):
    """
    Creates and returns a configured logger.
    """

    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logger = logging.getLogger("SystemMonitor")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(log_file)

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger