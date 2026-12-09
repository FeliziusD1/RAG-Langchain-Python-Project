# Networking

## The OSI and TCP/IP models
The OSI model has seven layers: physical, data link, network, transport, session, presentation and application. The practical TCP/IP model groups them into four: link, internet, transport and application.

## IP addresses
Every device on a network has an IP address. IPv4 uses four numbers such as 192.168.1.10. IPv6 uses longer addresses because IPv4 is running out. Private ranges such as 192.168.x.x are used inside home networks.

## TCP and UDP
- **TCP:** reliable and ordered. It sets up a connection and resends lost data. Used for web pages and email.
- **UDP:** fast with no guarantees. Used for video calls, games and DNS.

## DNS
The Domain Name System turns names such as example.com into IP addresses.

## HTTP and HTTPS
HTTP is the protocol of the web. Common methods are GET, POST, PUT and DELETE. HTTPS adds TLS encryption. Status codes: 200 OK, 301 redirect, 404 not found, 500 server error.

## Ports
A port number identifies a service on a device. Common ones: 80 HTTP, 443 HTTPS, 22 SSH, 53 DNS.

## DHCP, NAT and routers
DHCP automatically assigns IP addresses. NAT lets many devices share one public IP. A router forwards packets between networks.

## Useful commands
- `ping host` checks if a host is reachable.
- `tracert host` shows the route packets take on Windows.
- `ipconfig` shows your IP configuration on Windows.
- `nslookup name` queries DNS.

## Troubleshooting
No internet usually means checking, in order: the cable or Wi-Fi, the IP address, the gateway with ping, then DNS.
