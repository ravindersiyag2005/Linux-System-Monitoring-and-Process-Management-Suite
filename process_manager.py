import psutil


def get_top_processes():

    process_list = []

    for process in psutil.process_iter(['pid', 'name']):

        try:

            cpu = process.cpu_percent()
            memory = round(process.memory_percent(), 2)

            process_list.append({

                "pid": process.info["pid"],

                "name": process.info["name"],

                "cpu": cpu,

                "memory": memory

            })

        except:

            pass

    process_list = sorted(
        process_list,
        key=lambda x: x["cpu"],
        reverse=True
    )

    return process_list[:10]

def search_process(name):

    result = []

    for process in psutil.process_iter(['pid', 'name']):

        try:

            process_name = process.info["name"]

            if process_name and name.lower() in process_name.lower():

                result.append({

                    "pid": process.info["pid"],

                    "name": process_name

                })

        except:
            pass

    return result

import os


def kill_process(pid):

    try:

        pid = int(pid)

        current_pid = os.getpid()

        if pid == 0 or pid == current_pid:
            return False

        process = psutil.Process(pid)

        name = process.name().lower()

        if "system" in name or "idle" in name:
            return False

        process.terminate()

        return True

    except:
        return False