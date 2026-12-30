import platform
import psutil
import shutil
import os
def get_system():
    system = platform.system()
    return system

def get_machine():
    machine = platform.machine()
    return machine

def get_node():
    node = platform.node()
    return node

def get_cores():
    cores = os.cpu_count()
    return cores

def get_cpu_percent():
    cpu_percent = psutil.cpu_percent(interval=1)
    return cpu_percent

def get_ram_percent():
    ram = psutil.virtual_memory()
    return ram.percent

def get_disk_percent():
    disk = shutil.disk_usage("/")
    disk_percent = (disk.used*100)/disk.total 
    return round(disk_percent, 1)

def get_cpu_info():
    cpu_info = "Unknown"
    with open("/proc/cpuinfo") as cpuinfo:
        for info in cpuinfo:
            if info.startswith('model name'):
                inf = info.split(":")
                cpu_info = inf[1].strip()

                break
    return cpu_info

