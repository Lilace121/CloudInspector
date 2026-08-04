import pymysql
import yaml
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    "config.yaml"
)


def load_config():

    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)



def get_connection():

    config = load_config()

    db = config["database"]

    conn = pymysql.connect(

        host=db["host"],

        port=db["port"],

        user=db["username"],

        password=db["password"],

        database=db["database"],

        charset="utf8mb4"

    )

    return conn



def save_record(data):

    conn = get_connection()

    cursor = conn.cursor()


    sql = """
    INSERT INTO inspection_record
    (
        hostname,
        host_score,
        docker_score,
        k8s_score,
        total_score,
        level,
        message,
        risk_level
    )
    VALUES
    (
        %s,%s,%s,%s,%s,%s,%s,%s
    )
    """


    cursor.execute(
        sql,
        (
            data["hostname"],
            data["host_score"],
            data["docker_score"],
            data["k8s_score"],
            data["total_score"],
            data["level"],
            data.get("message"),
            data.get("risk_level")
        )
    )


    conn.commit()

    cursor.close()

    conn.close()



def get_history():

    conn = get_connection()

    cursor = conn.cursor(
        pymysql.cursors.DictCursor
    )


    cursor.execute(
        """
        SELECT *
        FROM inspection_record
        ORDER BY id DESC
        LIMIT 20
        """
    )


    result = cursor.fetchall()


    cursor.close()

    conn.close()


    return result
