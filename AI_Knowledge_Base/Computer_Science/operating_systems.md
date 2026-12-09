# Operating Systems

## What an OS does
An operating system manages hardware and gives programs a safe, shared way to use it. Its main jobs are process management, memory management, file systems and device drivers.

## Kernel
The kernel is the core of the OS and runs with full hardware privileges. Programs run in user mode and ask the kernel for services through system calls.

## Processes and threads
A **process** is a running program with its own memory. A **thread** is a unit of execution inside a process, and threads in one process share its memory. Threads are cheaper to create but need care to avoid race conditions.

## Scheduling
The scheduler decides which process gets the CPU next. Common approaches are round-robin, where each process gets a time slice, and priority scheduling. Switching between processes is a context switch.

## Memory management
- **Virtual memory:** each process sees its own address space, which the OS maps to physical RAM.
- **Paging:** memory is split into fixed-size pages.
- **Swap:** when RAM is full, pages can be moved to disk, which is much slower.

## Concurrency problems
- **Race condition:** the result depends on the timing of threads.
- **Deadlock:** processes wait for each other forever.
- Tools to prevent them include mutexes, semaphores and locks.

## File systems
A file system organises data on disk into files and directories. Examples are NTFS on Windows, ext4 on Linux and APFS on macOS.

## Common systems
Windows, Linux and macOS. Linux is open source and runs most servers.
