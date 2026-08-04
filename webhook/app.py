from fastapi import FastAPI, Request
import logging
import requests
import os
import uvicorn


app = FastAPI()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


logger = logging.getLogger("cloudinspector-webhook")


WECHAT_WEBHOOK = os.getenv(
    "WECHAT_WEBHOOK"
)


def send_wechat(message):

    if not WECHAT_WEBHOOK:
        logger.warning(
            "WECHAT_WEBHOOK not configured"
        )
        return


    data = {

        "msgtype": "markdown",

        "markdown": {

            "content":
            message

        }

    }


    try:

        r = requests.post(
            WECHAT_WEBHOOK,
            json=data,
            timeout=5
        )


        logger.info(
            "wechat response: %s",
            r.text
        )


    except Exception as e:

        logger.error(
            "wechat send failed: %s",
            e
        )



@app.post("/alert")
async def alert(request: Request):

    data = await request.json()


    alerts = data.get(
        "alerts",
        []
    )


    for alert in alerts:


        labels = alert.get(
            "labels",
            {}
        )


        annotations = alert.get(
            "annotations",
            {}
        )


        alert_name = labels.get(
            "alertname"
        )


        severity = labels.get(
            "severity"
        )


        summary = annotations.get(
            "summary"
        )


        message = f"""
## 🚨 CloudInspector 告警

**告警名称**
> {alert_name}

**级别**
> {severity}

**描述**
> {summary}

**状态**
> {alert.get('status')}

"""


        logger.info(
            message
        )


        send_wechat(
            message
        )


    return {

        "status":
        "received",

        "count":
        len(alerts)

    }



@app.get("/")
def index():

    return {

        "service":
        "CloudInspector Alert Webhook",

        "status":
        "running"

    }



if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=5678
    )
