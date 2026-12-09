# Cybersecurity

## The CIA triad
- **Confidentiality:** only authorised people can see the data.
- **Integrity:** data is not changed without permission.
- **Availability:** systems and data are accessible when needed.

## Common threats
- **Phishing:** fake emails or sites that trick people into giving up passwords.
- **Malware:** harmful software such as viruses, trojans and ransomware.
- **Ransomware:** encrypts files and demands payment.
- **SQL injection:** attacker input changes a database query. Prevent it with parameterised queries.
- **Cross-site scripting (XSS):** malicious scripts run in other users' browsers.
- **Man-in-the-middle:** an attacker intercepts traffic.
- **DDoS:** a flood of traffic that makes a service unavailable.

## Passwords and authentication
Use long, unique passwords and a password manager. Turn on multi-factor authentication (MFA). Servers should store passwords as salted hashes, never in plain text.

## Encryption
- **Symmetric:** one shared key, such as AES. Fast.
- **Asymmetric:** a public and private key pair, such as RSA. Used to exchange keys and sign data.
- **Hashing:** a one-way fingerprint of data, such as SHA-256.
- **TLS** protects data in transit on the web.

## Defences
Keep software updated, use a firewall, make backups (the 3-2-1 rule: three copies, two media types, one off-site) and give users only the access they need (least privilege).

## Safe habits
Do not click unknown links, check sender addresses, and avoid public Wi-Fi for sensitive tasks or use a VPN.
