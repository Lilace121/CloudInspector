#!/bin/bash

# CloudInspector Docker Check v1.0
# Docker Container Health Collector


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

TOTAL=$(docker ps -a -q | wc -l)

RUNNING=$(docker ps -q | wc -l)


STOPPED=$((TOTAL-RUNNING))


############################
# Abnormal Container Count
############################

ABNORMAL=0


for container in $(docker ps -a --format "{{.ID}}")
do

STATUS=$(docker inspect \
--format='{{.State.Status}}' \
${container})


if [ "$STATUS" != "running" ]
then

ABNORMAL=$((ABNORMAL+1))

fi


done



############################
# Health Status
############################


if [ "$DOCKER_STATUS" = "running" ] \
&& [ $ABNORMAL -eq 0 ]

then

STATUS="healthy"


elif [ $ABNORMAL -lt 3 ]

then

STATUS="warning"


else

STATUS="critical"

fi



############################
# Generate JSON
############################


cat > ${REPORT_FILE} <<EOF
{
    "time": "${DATE}",
    "docker_service": "${DOCKER_STATUS}",
    "total_container": ${TOTAL},
    "running_container": ${RUNNING},
    "stopped_container": ${STOPPED},
    "abnormal_container": ${ABNORMAL},
    "status": "${STATUS}"
}
EOF



echo "========== CloudInspector Docker Report =========="

cat ${REPORT_FILE}


echo ""

echo "Report saved:"
echo ${REPORT_FILE}
