from apscheduler.schedulers.blocking import BlockingScheduler

from task import run_task

from logger import logger


scheduler = BlockingScheduler()


def scheduled_job():

    logger.info(
        "Scheduler triggered inspection"
    )

    run_task()



scheduler.add_job(

    scheduled_job,

    "interval",

    minutes=5

)



def start_scheduler():

    logger.info(
        "CloudInspector Scheduler started"
    )


    try:

        scheduler.start()


    except (KeyboardInterrupt, SystemExit):

        logger.info(
            "CloudInspector Scheduler stopped"
        )



if __name__ == "__main__":

    start_scheduler()
