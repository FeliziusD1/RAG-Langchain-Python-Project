# Computer Infrastructure

## What is infrastructure?
Computer infrastructure is the hardware, software, networks and services that applications run on. It includes servers, storage, networking equipment and the operating systems and tools that manage them.

## Servers
A server is a computer that provides a service to other computers, such as hosting websites, databases or files. Servers can be physical machines or virtual machines.

## Virtualisation
A hypervisor lets one physical machine run several virtual machines (VMs), each with its own operating system. This makes better use of hardware and isolates workloads.

## Containers
Containers such as Docker package an application with its dependencies and share the host operating system kernel. They start faster and are lighter than VMs. Kubernetes manages many containers across many machines.

## Cloud computing
Cloud providers such as AWS, Azure and Google Cloud rent infrastructure over the internet.
- **IaaS:** virtual machines, storage and networks.
- **PaaS:** a platform to run your code without managing servers.
- **SaaS:** finished software, such as email or office tools.

## Storage
- **HDD:** spinning disks, cheap and slow.
- **SSD:** flash memory, fast.
- **RAID:** combines disks for speed or redundancy.
- **Backups:** copies of data stored elsewhere to recover from loss.

## Reliability
High availability uses redundancy so a failure does not stop the service. Load balancers spread traffic across servers. Monitoring and logging help find problems early.

## Hardware basics
- **CPU:** runs instructions.
- **RAM:** fast, temporary memory for running programs.
- **GPU:** processes many calculations in parallel, useful for graphics and AI.
- **Disk:** long-term storage.

## Infrastructure as code
Tools such as Terraform describe infrastructure in files so it can be versioned and recreated reliably.
