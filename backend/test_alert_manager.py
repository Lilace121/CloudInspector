from alert_manager import send_alert


data = {

    "hostname": "hzblcxy",

    "risk_level": "Warning",

    "level": "Excellent",

    "total_score": 91,

    "message": "Docker存在3个异常容器"

}


result = send_alert(data)


print(result)
