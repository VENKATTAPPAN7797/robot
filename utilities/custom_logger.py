import logging
class Log_Maker:
    @staticmethod
    def log_gen():
        logging.basicConfig(filename=".\\logs\\framework.log",format = '%(asctime)s:%(levelname)s:%(message)s',
                            datefmt="%Y-%m-%d %H:%M:%S",force=True)
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)

        #logger.debug("This is debug message")

        #logger.info("This is info message")

        #logger.warning("This is warning message")

        #logger.error("This is error message")

        #logger.critical("This is critical message")
        return logger