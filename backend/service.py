from analyzer import analyze
from database import save_record, get_history
from alert_manager import send_alert
from logger import logger
from metrics_service import refresh_metrics

import subprocess
import os
import socket



BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


SCRIPTS_DIR = os.path.join(
    BASE_DIR,
    "scripts"
)



def run_script(script):

    path = os.path.join(
        SCRIPTS_DIR,
        script
    )


    try:

        result = subprocess.run(

            [path],

            stdout=subprocess.PIPE,

            stderr=subprocess.PIPE,

            text=True

        )


        if result.returncode == 0:

            logger.info(
                f"Command success: {path}"
            )

        else:

            logger.error(
                f"Command failed: {path}"
            )


    except Exception as e:

        logger.error(
            f"Execute error {path}: {e}"
        )





def run_inspection():

    logger.info(
        "Start generating inspection report"
    )


    run_script("host_check.sh")

    run_script("docker_check.sh")

    run_script("k8s_check.sh")



    result = analyze()



    result["hostname"] = (
        os.environ.get("NODE_NAME")
        or
        os.environ.get("HOST_HOSTNAME")
        or
        socket.gethostname()
    )



    if result["risk_level"] == "Critical":

        result["message"] = "系统存在严重风险"


    elif result["risk_level"] == "Warning":

        result["message"] = "系统存在异常状态"


    else:

        result["message"] = None



    save_record(result)



    # 更新 Prometheus 指标
    refresh_metrics(
        result
    )



    logger.info(

        f"Inspection saved, "
        f"score={result['total_score']}, "
        f"health={result['health_level']}, "
        f"risk={result['risk_level']}, "
        f"message={result['message']}"

    )



    try:

        send_alert(result)


    except Exception as e:

        logger.error(
            f"Alert failed: {e}"
        )



    result["saved"] = True


    return result





def history():

    return get_history()



def generate_report():

    return run_inspection()
