import psutil
import time


def get_system_stats():

    cpu = psutil.cpu_percent(interval=1)

    ram = psutil.virtual_memory().percent

    disk = psutil.disk_usage('/').percent

    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = round(uptime_seconds / 3600, 2)

    users = len(psutil.users())

    network = psutil.net_io_counters()

    sent_mb = round(network.bytes_sent / (1024 * 1024), 2)
    recv_mb = round(network.bytes_recv / (1024 * 1024), 2)

    return {
        "cpu": cpu,
        "ram": ram,
        "disk": disk,
        "uptime": uptime_hours,
        "users": users,
        "sent": sent_mb,
        "recv": recv_mb
    }