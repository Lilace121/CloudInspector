from logger import logger



def send_alert(level, message):


    if level not in [
        "Warning",
        "Critical"
    ]:

        return False



    alert_content = {

        "level": level,

        "message": message

    }



    logger.warning(
        f"ALERT TRIGGERED: {alert_content}"
    )


    return True
