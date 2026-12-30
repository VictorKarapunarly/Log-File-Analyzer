def parse_failed_attempts(file_path):
    with open(file_path, "r") as f:
        failed_attempts = []
        for line in f:
            if "Failed password" in line:
    #iterating through every line in the log file to filter the failed login attemptes
                clean = line.strip()
                tokens = clean.split()
                timestamp = tokens[0] + " " + tokens[1] + " " + tokens[2]
                user = tokens[-6]
                ip = tokens[-4]
                failed_attempts.append((timestamp, user, ip))
    # grabbing all the desired information from the failed login attempts, put into tples, and 
    # appended to a list "failed_attempts"

    return failed_attempts
