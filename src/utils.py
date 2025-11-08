"""
Utility functions for chat application
"""
from datetime import datetime
from config import TIMESTAMP_FORMAT


def format_message(message):
    """Format message with timestamp"""
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)
    return f"[{timestamp}] {message}"


def log_message(username, message, address):
    """Log message to console (can be extended to log to file)"""
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)
    log_entry = f"[{timestamp}] {username} ({address[0]}:{address[1]}): {message}"
    # In the future, this could write to a log file
    # with open('chat.log', 'a') as f:
    #     f.write(log_entry + '\n')
    return log_entry

