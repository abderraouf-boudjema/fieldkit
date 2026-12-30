def check_health(ram_percent, disk_percent, cpu_percent, internet, dns_status):
    warnings = []
    if ram_percent >= 90.0:
        warnings.append('High Memory Usage!')

    if disk_percent >= 90.0:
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


