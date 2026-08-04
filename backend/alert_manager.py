import yaml
import os
import time
import smtplib

from email.mime.text import MIMEText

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


# 告警冷却时间
last_alert_time = 0



def load_config():

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return yaml.safe_load(f)



def send_email(message):

    config = load_config()


    email_config = config.get(
        "email",
        {}
    )


    if not email_config.get(
        "enabled",
        False
    ):

        return



    msg = MIMEText(
        message,
        "plain",
        "utf-8"
    )


    msg["Subject"] = "[CloudInspector Alert]"

    msg["From"] = email_config["username"]

    msg["To"] = email_config["receiver"]



    server = smtplib.SMTP(
        email_config["smtp_server"],
        email_config["smtp_port"]
    )


    server.starttls()


    server.login(
        email_config["username"],
        email_config["password"]
    )


    server.sendmail(
        email_config["username"],
        email_config["receiver"],
        msg.as_string()
    )


    server.quit()


    logger.info(
        "Alert email sent"
    )



def send_alert(data):

    global last_alert_time


    config = load_config()


    alert_config = config.get(
        "alert",
        {}
    )


    if not alert_config.get(
        "enabled",
        False
    ):

        return None



    current_level = data.get(
        "risk_level"
    )


    allow_level = alert_config.get(
        "level"
    )


    if current_level != allow_level:

        return None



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



    email_content = f"""
CloudInspector 检测到异常

主机:
{data.get("hostname")}

风险等级:
{current_level}

异常信息:
{data.get("message")}

综合评分:
{data.get("total_score")}

时间:
{time.strftime("%Y-%m-%d %H:%M:%S")}
"""


    try:

        send_email(
            email_content
        )


    except Exception as e:


        logger.error(
            f"Email sending failed: {e}"
        )



    return alert_message
