import yaml
import os
import time

from logger import logger


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    "config.yaml"
)


# 告警冷却时间记录
last_alert_time = 0


def load_config():

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return yaml.safe_load(f)



def send_alert(data):

    global last_alert_time


    config = load_config()


    alert_config = config.get(
        "alert",
        {}
    )


    # 告警关闭

    if not alert_config.get(
        "enabled",
        False
    ):

        return None



    current_level = data.get(
        "level"
    )


    allow_level = alert_config.get(
        "level"
    )


    # 等级不匹配

    if current_level != allow_level:

        return None



    # 防止重复告警

    now = time.time()


    if now - last_alert_time < 60:

        logger.info(
            "Alert ignored by cooldown"
        )

        return None



    last_alert_time = now



    alert_message = {

        "level": current_level,

        "message": data.get(
            "message"
        )

    }


    logger.warning(
        f"ALERT TRIGGERED: {alert_message}"
    )


    return alert_message
