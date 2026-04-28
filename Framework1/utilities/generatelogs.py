import logging
logging.basicConfig(filename="../logs/logfill1.log", format='%(asctime)s : %(levelname)s : %(message)s',
                    datefmt='%d-%b-%y %H:%M:%S', level=logging.INFO)

log=logging.getLogger()
log.error("I am in error block")
