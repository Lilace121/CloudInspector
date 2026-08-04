import service

from logger import logger

from metrics_service import refresh_metrics



def run_task():

    logger.info(
        "========== Scheduled inspection started =========="
    )


    try:

        report = service.generate_report()


        refresh_metrics(
            report["total_score"]
        )


        logger.info(
            f"Scheduled inspection finished: {report}"
        )


        return report


    except Exception as e:

        logger.error(
            f"Scheduled inspection failed: {e}"
        )

        return None
