import platform
from os import cpu_count
import psutil 
import shutil
import subprocess
import socket

warnings = []
#===========System Information==================
print("Your system is: ", platform.system())
print("Your machine is: ", platform.machine())
print("Your node is: ", platform.node())
print("The number of CPU logical cores is: ",cpu_count())
print("CPU usage (%): ", psutil.cpu_percent(interval=1))
ram = psutil.virtual_memory()
print("RAM usage (%): ", ram.percent)
disk = shutil.disk_usage("/")
usage = (disk.used*100)/disk.total
print('Disk usage (%): ',round(usage,1))

with open("/proc/cpuinfo") as cpuinfo:
    
    for info in cpuinfo: 
        if info.startswith('model name'):
            inf = info.split(":")
            print("Your CPU model is: ", inf[1].strip())

            break

result = subprocess.run(
        ["ping","-c","1","8.8.8.8"],
        capture_output=True,
        text=True,
        timeout=5,

)

if result.returncode == 0:
    print('Internet: OK')
else:
    print('Internet: FAIL')



try:
    socket.gethostbyname("google.com")
    print("DNS: OK")
    dns = 1

except Exception as e: 
    print("DNS: FAIL", e)
    dns = 0
#==============================================
# =============Warnings Check==================
if ram.percent >= 90.0:
    warnings.append('High Memory Usage!')

if usage >= 90.0:
    warnings.append('High Disk Usage!')
if dns == 0:
    warnings.append('DNS not Working!')

if len(warnings) == 0:
    print('No Warnings Found!')
else:
    for warning in warnings:
        print(warning)

===============================================        
