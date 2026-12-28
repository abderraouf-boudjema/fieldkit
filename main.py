import platform
from os import cpu_count
import psutil 
import shutil
import subprocess
import socket
import json 

warnings = []
#===========System Information==================
print("Your system is: ", platform.system())
print("Your machine is: ", platform.machine())
print("Your node is: ", platform.node())
print("The number of CPU logical cores is: ",cpu_count())
cpu_usage = psutil.cpu_percent(interval=1)
print("CPU usage (%): ", cpu_usage)
ram = psutil.virtual_memory()
print("RAM usage (%): ", ram.percent)
disk = shutil.disk_usage("/")
usage = (disk.used*100)/disk.total
print('Disk usage (%): ',round(usage,1))

cpu_info = "Unknown"
with open("/proc/cpuinfo") as cpuinfo:
    
    for info in cpuinfo: 
        if info.startswith('model name'):
            inf = info.split(":")
            cpu_info = inf[1].strip()
            print("Your CPU model is: ", cpu_info)

            break

result = subprocess.run(
        ["ping","-c","1","8.8.8.8"],
        capture_output=True,
        text=True,
        timeout=5,

)

if result.returncode == 0:
    print('Internet: OK')
    internet = "OK"
else:
    print('Internet: FAIL')
    internet = "FAIL"



try:
    socket.gethostbyname("google.com")
    print("DNS: OK")
    dns_status = "OK"

except Exception as e: 
    print("DNS: FAIL", e)
    dns_status = "FAIL"

#==============================================
# =============Warnings Check==================
if ram.percent >= 90.0:
    warnings.append('High Memory Usage!')

if usage >= 90.0:
    warnings.append('High Disk Usage!')

if dns_status == "FAIL":
    warnings.append('DNS not Working!')

if internet == "FAIL":
    warnings.append('Internet not working!')

if len(warnings) == 0:
    print('No Warnings Found!')
else:
    for warning in warnings:
        print(warning)

#===============================================

report = {
        "system": platform.system(),
        "ram_percent": ram.percent,
        "disk_usage": round(usage,1),
        "warnings" : warnings,
        "cpu_model": cpu_info,
        "cpu_percent": cpu_usage,
        "dns": dns_status,
        "internet": internet,
}

with open("report.json","w") as f:
    json.dump(report, f,  indent=4)

print(json.dumps(report,indent=4))


