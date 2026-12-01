
# Networking Fundamentals

## 1. What Is Computer Networking?

Computer networking allows devices and systems to exchange data through communication protocols.

Networking is essential for cloud infrastructure, distributed applications, containers, and remote administration.

## 2. IP Addresses

An IP address identifies a network interface within an IP network.

Two major versions exist:

- IPv4: uses 32-bit addresses, commonly written in dotted decimal notation.
- IPv6: uses 128-bit addresses, written in hexadecimal notation.

A private IPv4 address is intended for internal networks and is not directly routable across the public internet.

Common private IPv4 ranges:

- 10.0.0.0/8
- 172.16.0.0/12
- 192.168.0.0/16

## 3. Subnets and CIDR

A subnet divides a network into smaller address ranges.

CIDR notation represents an IP address and its network prefix length.

Example:

`192.168.1.0/24`

The `/24` prefix indicates that the first 24 bits represent the network portion.

Subnetting helps organize networks, control address allocation, and separate infrastructure components.

## 4. DNS

The Domain Name System (DNS) translates domain names into IP addresses and provides other types of DNS records.

Common DNS record types:

- A: maps a name to an IPv4 address.
- AAAA: maps a name to an IPv6 address.
- CNAME: creates an alias for another domain name.
- MX: identifies mail servers.
- TXT: stores text information used by services and domain verification.

DNS resolution can be checked using tools such as `nslookup` and `dig`.

## 5. TCP and UDP

TCP and UDP are transport-layer protocols.

TCP provides a connection-oriented communication mechanism with reliable, ordered delivery.

UDP provides connectionless datagram delivery without guaranteeing delivery or ordering.

Common use cases:

- TCP: HTTP, HTTPS, SSH, and database connections.
- UDP: DNS queries, real-time communication, and streaming protocols.

## 6. Common Network Ports

A port identifies a service endpoint on a host.

Common ports include:

- 22: SSH.
- 53: DNS.
- 80: HTTP.
- 443: HTTPS.
- 3306: MySQL.
- 5432: PostgreSQL.
- 6379: Redis.
- 8080: commonly used for alternative HTTP services.

Actual application port configuration may differ.

## 7. HTTP and HTTPS

HTTP is an application-layer protocol used for communication between clients and servers.

HTTPS is HTTP protected by TLS.

Common HTTP methods:

- GET: retrieves a resource.
- POST: submits data or requests resource creation.
- PUT: replaces a resource representation.
- PATCH: partially updates a resource.
- DELETE: requests resource deletion.

Common status codes:

- 200: OK.
- 201: Created.
- 400: Bad Request.
- 401: Unauthorized.
- 403: Forbidden.
- 404: Not Found.
- 500: Internal Server Error.
- 503: Service Unavailable.

## 8. Firewalls

A firewall controls network traffic based on configured rules.

Rules may consider source addresses, destination addresses, protocols, and ports.

Security groups in AWS act as stateful virtual firewalls associated with network interfaces.

Network ACLs in AWS are stateless and operate at the subnet level.

## 9. Network Troubleshooting

Useful commands:

- `ping`: tests network reachability using ICMP.
- `traceroute`: displays the path packets take toward a destination.
- `ip addr`: displays network interface addresses on Linux.
- `ip route`: displays routing information.
- `ss -tuln`: displays listening TCP and UDP sockets.
- `curl`: sends requests to URLs and displays responses.
- `dig`: performs DNS queries.

A successful ping does not guarantee that a specific application port is reachable.

## 10. Networking in Cloud Infrastructure

Cloud networks use virtual networking components to connect resources securely.

Examples include:

- Virtual Private Clouds.
- Subnets.
- Route tables.
- Internet gateways.
- NAT gateways.
- Load balancers.
- Network firewalls.

Correct network configuration is necessary for application availability, isolation, and secure communication.

## Sources

- https://www.rfc-editor.org/rfc/rfc791
- https://www.rfc-editor.org/rfc/rfc8200
- https://www.rfc-editor.org/rfc/rfc1034
- https://www.rfc-editor.org/rfc/rfc9293
- https://developer.mozilla.org/en-US/docs/Web/HTTP
- https://man7.org/linux/man-pages/man8/ip.8.html

Document type: Curated technical notes
Topic: Networking fundamentals
