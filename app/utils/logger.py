"""
This module sets up the logging configuration for the application.
"""
import logging
import coloredlogs
from app.core.config import config


LOG_LEVEL = logging.DEBUG if config.DEBUG else logging.INFO
LOG_FORMAT = "%(asctime)s | %(levelname)s: %(message)s"
LOG_DATEFMT = "%Y-%m-%d %H:%M:%S"

coloredlogs.install(
    level=LOG_LEVEL,
    fmt=LOG_FORMAT,
    datefmt=LOG_DATEFMT,
    level_styles={
        'debug': {'color': 'green'},
        'info': {'color': 'white'},
        'warning': {'color': 'yellow'},
        'error': {'color': 'red'},
        'critical': {'color': 'red', 'bold': True}
    },
    field_styles={
        'asctime': {'color': 'cyan', 'dim': True},
        'levelname': {'color': 'white', 'bold': True}
    }
)
