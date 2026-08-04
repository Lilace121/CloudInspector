#!/bin/bash

# CloudInspector Docker Check v2.0
# Docker Container Health Collector


REPORT_DIR="../reports"

mkdir -p ${REPORT_DIR}


TIME=$(date "+%Y%m%d_%H%M%S")
DATE=$(date "+%Y-%m-%d %H:%M:%S")


REPORT_FILE="${REPORT_DIR}/docker_${TIME}.json"


############################
# Docker Service
############################

if systemctl is-active --quiet docker
then
    DOCKER_STATUS="running"
else
    DOCKER_STATUS="stopped"
fi



############################
# Container Statistics
############################

TOTAL=$(docker ps -a -q | wc -l)

RUNNING=$(docker ps -q | wc -l)


ABNORMAL=0


CONTAINER_DATA=""



############################
# Container Detail
############################


for id in $(docker ps -a -q)

do


NAME=$(docker inspect \
--format='{{.Name}}' \
$id | sed 's#^/##')


STATUS=$(docker inspect \
--format='{{.State.Status}}' \
$id)


RESTART=$(docker inspect \
--format='{{.RestartCount}}' \
$id)



if [ "$STATUS" != "running" ]
then

    ABNORMAL=$((ABNORMAL+1))

fi



CONTAINER_DATA="${CONTAINER_DATA}
        {
            \"name\":\"${NAME}\",
            \"status\":\"${STATUS}\",
            \"restart_count\":${RESTART}
        },"


done



# 删除最后一个逗号

CONTAINER_DATA=$(echo "${CONTAINER_DATA}" | sed '$ s/,$//')



############################
# Health Status
############################


if [ "$DOCKER_STATUS" = "running" ] \
&& [ $ABNORMAL -eq 0 ]

then

STATUS="healthy"


elif [ $ABNORMAL -lt 5 ]

then

STATUS="warning"


else

STATUS="critical"


fi



############################
# JSON Report
############################


cat > ${REPORT_FILE} <<EOF
{
    "time":"${DATE}",

    "docker_service":"${DOCKER_STATUS}",

    "total_container":${TOTAL},

    "running_container":${RUNNING},

    "abnormal_count":${ABNORMAL},

    "status":"${STATUS}",

    "containers":[
${CONTAINER_DATA}
    ]
}
EOF



echo "========== CloudInspector Docker Report =========="

cat ${REPORT_FILE}


echo ""

echo "Report saved:"
echo ${REPORT_FILE}
