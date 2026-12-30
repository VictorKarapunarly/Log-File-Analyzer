# this is file is used to recognize patterns in the log file like amount of ip addreses
def analyze_failed_attempts(events, threshold=5):
    ip_count = {}
    for timestamp, user, ip in events:
        if ip not in ip_count:
            ip_count[ip] = 0
        ip_count[ip] += 1

    suspicious_ips = {}
    for ip, count in ip_count.items():
        if count >= threshold:
            suspicious_ips[ip] = count
    return suspicious_ips