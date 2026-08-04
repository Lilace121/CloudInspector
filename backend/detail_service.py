import socket

from collector import collect_all


def get_detail_latest():

    data = collect_all()


    return {

        "hostname": socket.gethostname(),

        "host": {

            "cpu": data["host"]["cpu"],

            "memory": data["host"]["memory"],

            "disk": data["host"]["disk"]

        },


        "docker": {

            "total": data["docker"]["total"],

            "running": data["docker"]["running"],

            "error": data["docker"]["error"]

        },


        "kubernetes": {

            "nodes": data["kubernetes"]["nodes"],

            "pods": data["kubernetes"]["pods"],

            "failed": data["kubernetes"]["failed"]

        }

    }
