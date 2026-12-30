# Man pages for Beej's Guide to Network Programming

Ordered by [Beej's](https://beej.us/guide/bgnet/) chapters. `bind(2)` means page `bind` in section 2, opened with `man 2 bind`.
Sections: 1 = commands, 2 = system calls, 3 = library functions, 4 = protocols (macOS), 7 = protocols (Linux), 8 = admin tools.

Everything here is installed on the Mac and works offline, except the Linux table at the end.

## Compiling and debugging

| Page | Use it for |
| --- | --- |
| `clang(1)` | Compiler stages and options |
| `lldb(1)` | Debugger |

## Beej ch. 3: addresses and byte order

| Page | Use it for |
| --- | --- |
| `byteorder(3)` | `htons`, `htonl`, `ntohs`, `ntohl` |
| `inet_pton(3)`, `inet_ntop(3)` | Converting addresses between text and binary |

## Beej ch. 5: system calls

| Page | Beej | Use it for |
| --- | --- | --- |
| `getaddrinfo(3)` | 5.1 | Turning a host and port into socket addresses; also `freeaddrinfo` |
| `gai_strerror(3)` | 5.1 | Error text for `getaddrinfo`, which doesn't report through `errno` alone |
| `socket(2)` | 5.2 | Creating a socket |
| `bind(2)` | 5.3 | Attaching a local address and port |
| `setsockopt(2)` | 5.3 | Socket options, including address reuse |
| `connect(2)` | 5.4 | Connecting to a remote address |
| `listen(2)` | 5.5 | Accepting connections, and the backlog |
| `accept(2)` | 5.6 | Taking a connection off the queue |
| `send(2)`, `recv(2)` | 5.7, 5.8 | Sending and receiving; also cover `sendto` and `recvfrom` |
| `close(2)`, `shutdown(2)` | 5.9 | Ending a connection |
| `getpeername(2)` | 5.10 | Address of the other end |

## Beej ch. 6: client and server

| Page | Use it for |
| --- | --- |
| `fork(2)` | Beej's stream server uses one process per client |
| `waitpid(2)`, `sigaction(2)` | Cleaning up finished child processes |

## Beej ch. 7: blocking and multiplexing

| Page | Beej | Use it for |
| --- | --- | --- |
| `fcntl(2)` | 7.1 | Making a socket non-blocking |
| `poll(2)` | 7.2 | Waiting on many sockets |
| `select(2)` | 7.3 | The older way to do the same |

## Errors

| Page | Use it for |
| --- | --- |
| `intro(2)` | List of `errno` values and their meanings |
| `perror(3)`, `strerror(3)` | Turning `errno` into text |

Each system call's page also has an ERRORS section.

## Protocols

| Page | Use it for |
| --- | --- |
| `ip(4)`, `tcp(4)`, `udp(4)` | Protocol behaviour and socket options |

## Checking what's happening

| Page | Use it for |
| --- | --- |
| `nc(1)` | A ready-made TCP/UDP client or server to test against |
| `netstat(1)`, `lsof(8)` | Seeing open sockets and who owns them |
| `tcpdump(1)` | Watching packets |

## Linux: not on the Mac

The network namespaces in this project are Linux-only, and macOS pages can differ in options and errors.
Save these before going offline, or read them on a Linux machine with man pages installed.

| Page | Use it for |
| --- | --- |
| [`socket(7)`](https://man7.org/linux/man-pages/man7/socket.7.html) | Socket-level options |
| [`ip(7)`](https://man7.org/linux/man-pages/man7/ip.7.html) | IPv4 addresses and options |
| [`tcp(7)`](https://man7.org/linux/man-pages/man7/tcp.7.html) | TCP options |
| [`udp(7)`](https://man7.org/linux/man-pages/man7/udp.7.html) | UDP behaviour |
