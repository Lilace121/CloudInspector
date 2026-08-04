#!/bin/bash

# CloudInspector Kubernetes Check v1.0


REPORT_DIR="../reports"

mkdir -p ${REPORT_DIR}


TIME=$(date "+%Y%m%d_%H%M%S")
DATE=$(date "+%Y-%m-%d %H:%M:%S")


REPORT_FILE="${REPORT_DIR}/k8s_${TIME}.json"


############################
# Node Check
############################


NODE_TOTAL=$(kubectl get nodes --no-headers | wc -l)


NODE_READY=$(kubectl get nodes --no-headers | grep Ready | wc -l)



############################
# Pod Check
############################


POD_TOTAL=$(kubectl get pods -A --no-headers | wc -l)


POD_RUNNING=$(kubectl get pods -A --no-headers | grep Running | wc -l)


POD_FAILED=$(kubectl get pods -A --no-headers | \
grep -E "Error|CrashLoopBackOff|Pending" | wc -l)



############################
# Deployment Check
############################


DEPLOY_TOTAL=$(kubectl get deployment -A --no-headers | wc -l)


DEPLOY_AVAILABLE=$(kubectl get deployment -A --no-headers | \
awk '{print $4}' | grep -v '^0$' | wc -l)



############################
# Status
############################


if [ ${NODE_READY} -eq ${NODE_TOTAL} ] \
&& [ ${POD_FAILED} -eq 0 ]

then

STATUS="healthy"


elif [ ${POD_FAILED} -lt 3 ]

then

STATUS="warning"


else

STATUS="critical"

fi



############################
# JSON
############################


cat > ${REPORT_FILE} <<EOF
{
    "time":"${DATE}",

    "node_total":${NODE_TOTAL},

    "node_ready":${NODE_READY},

    "pod_total":${POD_TOTAL},

    "pod_running":${POD_RUNNING},

    "pod_failed":${POD_FAILED},

    "deployment_total":${DEPLOY_TOTAL},

    "deployment_available":${DEPLOY_AVAILABLE},

    "status":"${STATUS}"
}
EOF



echo "========== CloudInspector Kubernetes Report =========="

cat ${REPORT_FILE}


echo ""

echo "Report saved:"
echo ${REPORT_FILE}
