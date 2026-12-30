import socket
import subprocess

def check_dns():
    try:
        socket.gethostbyname("google.com")
        dns_status = "OK"

    except Exception as e:
        dns_status = "FAIL"
    return dns_status

#answer_dns= check_dns()
#print("The check_dns() function gave back", answer_dns)

def check_ping():

    result = subprocess.run(
            ["ping","-c","1","8.8.8.8"],
            capture_output=True,
            text=True,
            timeout=5,

    )   

    if result.returncode == 0:
        return "OK"
    else:
        return "FAIL"

#answer_ping = check_ping()
#print("The check_ping() function gave back", answer_ping)
