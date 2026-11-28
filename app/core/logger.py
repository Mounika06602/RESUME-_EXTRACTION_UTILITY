import logging

# Define a function to configure and return a logger instance
def setup_logger():
    # setup basic logging configuration with timestamp, logger name, level, and message
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    # Return a specific logger for the application
    return logging.getLogger("resume_extractor")

# Instantiate a global logger object for use across the application
log = setup_logger()
