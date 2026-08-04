#!/bin/bash

# CloudInspector Host Check v2


REPORT_DIR="../reports"

mkdir -p ${REPORT_DIR}


TIME=$(date "+%Y%m%d_%H%M%S")
DATE=$(date "+%Y-%m-%d %H:%M:%S")


HOSTNAME=$(hostname)


# CPU

CPU_USAGE=$(top -bn1 | grep "Cpu(s)" | awk '{print $2+$4}')


# Memory

MEM_TOTAL=$(free -m | awk '/Mem:/ {print $2}')

MEM_USED=$(free -m | awk '/Mem:/ {print $3}')

MEM_USAGE=$((MEM_USED*100/MEM_TOTAL))


# Disk

DISK_USAGE=$(df / | awk 'NR==2 {print $5}' | tr -d '%')


# Load

LOAD=$(cat /proc/loadavg | awk '{print $1}')


LOAD_INT=${LOAD%.*}


# Health Status

if [ ${LOAD_INT} -lt 4 ] && [ ${DISK_USAGE} -lt 80 ] && [ ${MEM_USAGE} -lt 80 ]
then
    STATUS="healthy"

elif [ ${LOAD_INT} -lt 8 ] && [ ${DISK_USAGE} -lt 90 ]
then
    STATUS="warning"

else
    STATUS="critical"

fi


REPORT_FILE="${REPORT_DIR}/host_${TIME}.json"


cat > ${REPORT_FILE} <<EOF
{
    "hostname": "${HOSTNAME}",
    "time": "${DATE}",
    "cpu_usage": ${CPU_USAGE},
    "memory_usage": ${MEM_USAGE},
    "disk_usage": ${DISK_USAGE},
    "load_average": ${LOAD},
    "status": "${STATUS}"
}
EOF


echo "========== CloudInspector Report =========="

cat ${REPORT_FILE}


echo ""

echo "Report saved:"
echo ${REPORT_FILE}
