import pymysql



def get_connection():

    return pymysql.connect(

        host="localhost",

        user="cloudinspector",

        password="Cloud@123456",

        database="cloudinspector",

        charset="utf8mb4"

    )



def save_record(
        hostname,
        host_score,
        docker_score,
        k8s_score,
        total_score,
        level,
        message
):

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
        message
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s)
    """



    cursor.execute(

        sql,

        (
            hostname,
            host_score,
            docker_score,
            k8s_score,
            total_score,
            level,
            message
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


    sql = """
    SELECT
        id,
        hostname,
        host_score,
        docker_score,
        k8s_score,
        total_score,
        level,
        message,
        create_time
    FROM inspection_record
    ORDER BY create_time DESC
    """



    cursor.execute(sql)


    result = cursor.fetchall()


    cursor.close()

    conn.close()


    return result
