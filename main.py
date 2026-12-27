import platform
from os import cpu_count
 

print("Your system is: ", platform.system())
print("Your machine is: ", platform.machine())
print("Your node is: ", platform.node())
print("The number of CPU logical cores is: ",cpu_count())

with open("/proc/cpuinfo") as cpuinfo:
    
    for info in cpuinfo: 
        if info.startswith('model name'):
            inf = info.split(":")
            print("Your CPU model is: ", inf[1].strip())

            break


