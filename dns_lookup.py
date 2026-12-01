import socket

domain = input("Enter domain name: ")

try:
    results = socket.getaddrinfo(domain, None)

    ipv4 = set()
    ipv6 = set()

    for result in results:
        address = result[4][0]

        if ":" in address:
            ipv6.add(address)
        else:
            ipv4.add(address)

    print("\nDNS Lookup Results")
    print("=================")

    print("\nIPv4 Addresses:")
    for ip in sorted(ipv4):
        print(ip)

    print("\nIPv6 Addresses:")
    for ip in sorted(ipv6):
        print(ip)

except socket.gaierror:
    print("DNS lookup failed. Check the domain name.")