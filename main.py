import platform
from os import cpu_count
import psutil 
import shutil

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


