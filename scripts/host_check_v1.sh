#!/bin/bash

# CloudInspector Linux Host Check
# Author: hzblcxy

REPORT_DIR="../reports"
DATE=$(date "+%Y-%m-%d %H:%M:%S")

mkdir -p $REPORT_DIR


echo "========== CloudInspector Host Check =========="

echo "Time: $DATE"


# 主机信息
echo ""
echo "[Host Info]"
hostname
uptime


# CPU 使用率
echo ""
echo "[CPU Usage]"

CPU=$(top -bn1 | grep "Cpu(s)" | awk '{print $2+$4}')

echo "CPU Usage: ${CPU}%"


# 内存

echo ""
echo "[Memory Usage]"

free -h


# 磁盘

echo ""
echo "[Disk Usage]"

df -h | grep -v tmpfs


# Load

echo ""
echo "[Load Average]"

uptime | awk -F'load average:' '{print $2}'


# inode

echo ""
echo "[Inode Usage]"

df -i | grep -v tmpfs


echo ""
echo "========== Check Complete =========="
