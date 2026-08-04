#!/bin/bash

# CloudInspector Docker Check v3.0
# Normal Docker Container Health Check


REPORT_DIR="../reports"

mkdir -p ${REPORT_DIR}


TIME=$(date "+%Y%m%d_%H%M%S")
DATE=$(date "+%Y-%m-%d %H:%M:%S")


REPORT_FILE="${REPORT_DIR}/docker_${TIME}.json"



############################
# Docker Service Check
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


TOTAL=0
RUNNING=0
ABNORMAL=0


CONTAINER_DATA=""



############################
# Normal Docker Container
############################


for id in $(docker ps -a -q)

do

NAME=$(docker inspect \
--format='{{.Name}}' \
$id | sed 's#^/##')


# Ignore Kubernetes containers

if [[ $NAME == k8s_* ]]
then

continue

fi



TOTAL=$((TOTAL+1))



STATUS=$(docker inspect \
--format='{{.State.Status}}' \
$id)



RESTART=$(docker inspect \
--format='{{.RestartCount}}' \
$id)



if [ "$STATUS" = "running" ]
then

RUNNING=$((RUNNING+1))


else

ABNORMAL=$((ABNORMAL+1))

fi



if [ ${RESTART} -gt 5 ]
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



# remove last comma

CONTAINER_DATA=$(echo "${CONTAINER_DATA}" | sed '$ s/,$//')



############################
# Health Status
############################


if [ "$DOCKER_STATUS" = "running" ] \
&& [ ${ABNORMAL} -eq 0 ]

then

STATUS="healthy"


elif [ ${ABNORMAL} -lt 3 ]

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
