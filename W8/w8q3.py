##log1 = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]
##log2 = ["10.0.0.1", "8.8.8.8", "192.168.1.1"]
n1 = int(input("Enter number of IPs in log 1: "))
log1 = []
for i in range(n1):
    ip = input("Enter IP: ")
    log1.append(ip)
n2 = int(input("Enter number of IPs in log 2: "))
log2 = []
for i in range(n2):
    ip = input("Enter IP: ")
    log2.append(ip)

common_ips = list(set(log1) & set(log2))
print("Suspicious IPs:", common_ips)
