import logging
import os


LOG_DIR = "logs"


if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


logging.basicConfig(

    level=logging.INFO,

    format=
    "%(asctime)s - %(levelname)s - %(message)s",

    handlers=[

        logging.FileHandler(
            f"{LOG_DIR}/cloudinspector.log",
            encoding="utf-8"
        ),

        logging.StreamHandler()

    ]

)


logger = logging.getLogger("CloudInspector")
