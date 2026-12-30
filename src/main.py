import platform
from os import cpu_count
import psutil 
import shutil
import subprocess
import socket
import json 
import core.network
import core.system
from diagnostics.health import check_health

system = core.system.get_system()
machine = core.system.get_machine()
node = core.system.get_node()
cores = core.system.get_cores()
cpu_percent = core.system.get_cpu_percent()
ram_percent = core.system.get_ram_percent()
disk_percent = core.system.get_disk_percent()
cpu_info = core.system.get_cpu_info()
internet = core.network.check_ping()
dns_status = core.network.check_dns()

warnings = check_health(ram_percent, disk_percent, cpu_percent, internet, dns_status)

report = {
        "system": system,
        "ram_percent": ram_percent,
        "disk_usage": disk_percent,
        "warnings" : warnings,
        "cpu_model": cpu_info,
        "cpu_percent": cpu_percent,
        "dns": dns_status,
        "internet": internet,
}

with open("report.json","w") as f:
    json.dump(report, f,  indent=4)

print(json.dumps(report,indent=4))


