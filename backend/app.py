from fastapi import FastAPI, Response

from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

import threading

import service

from detail_service import get_detail_latest

from scheduler import start_scheduler



app = FastAPI(

    title="CloudInspector",

    description="Enterprise Server Inspection Platform"

)



@app.on_event("startup")
def startup_event():

    thread = threading.Thread(

        target=start_scheduler,

        daemon=True

    )

    thread.start()





@app.get("/health")
def health():

    return {

        "status": "running",

        "service": "CloudInspector"

    }





@app.get("/report")
def report():

    return service.generate_report()





@app.get("/history")
def history():

    return service.history()





@app.get("/latest")
def latest():

    return service.get_latest()





@app.get("/statistics")
def statistics():

    return service.get_statistics()





@app.get("/detail/latest")
def detail_latest():

    return get_detail_latest()





@app.get("/metrics")
def metrics():

    return Response(

        content=generate_latest(),

        media_type=CONTENT_TYPE_LATEST

    )
