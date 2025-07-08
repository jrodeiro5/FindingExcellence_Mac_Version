"""
Logging setup module (Mac Version).

This module configures the application's logging system,
with Mac-specific path handling and log directory management.
"""

import logging
import os
import platform

# Default log file
LOG_FILE = "finding_excellence.log"

def setup_logging(log_file=LOG_FILE, level=logging.INFO):
    """
    Set up logging for the application with Mac-specific optimizations.
    
    Args:
        log_file: Path to the log file
        level: Logging level
        
    Returns:
        logging.Logger: Configured logger
    """
    # Get the appropriate log file path
    log_path = _get_log_path(log_file)
    
    # Configure basic logging
    logging.basicConfig(
        filename=log_path,
        level=level,
        format='%(asctime)s - %(levelname)s - %(module)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        encoding='utf-8'
    )
    
    # Create a logger for the application
    logger = logging.getLogger('finding_excellence')
    
    # Add console handler if not already added
    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter(
            '%(levelname)s: %(message)s'
        ))
        logger.addHandler(console_handler)
    
    # Log platform information
    logger.info(f"Logging initialized on {platform.system()} {platform.release()}")
    logger.info(f"Log file: {log_path}")
    
    return logger

def _get_log_path(log_file):
    """
    Get the appropriate log file path for the platform.
    
    Args:
        log_file: Base log file name
        
    Returns:
        str: Full path to log file
    """
    if platform.system() == "Darwin":
        # Mac-specific: Use Logs directory in Application Support
        app_support = os.path.expanduser("~/Library/Application Support")
        app_dir = os.path.join(app_support, "FindingExcellence")
        logs_dir = os.path.join(app_dir, "Logs")
        
        # Create directory if it doesn't exist
        try:
            os.makedirs(logs_dir, exist_ok=True)
            return os.path.join(logs_dir, log_file)
        except OSError as e:
            # Fall back to current directory
            print(f"Warning: Could not create logs directory: {e}")
            return log_file
    else:
        # Other platforms: use current directory
        return log_file
