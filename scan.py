import asyncio
import socket
import time


# Resolves the hostname and returns its IPv4 address.
def resolve_host(host):
    try:
        addresses = socket.getaddrinfo(
            host,
            None,
            socket.AF_INET
        )

        return addresses[0][4][0]

    except socket.gaierror:
        return None


# Returns the service name associated with a TCP port.
def get_service(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


# Attempts to establish an asynchronous TCP connection to a port.
async def scan_port(ip, port, timeout, semaphore):
    async with semaphore:
        try:
            # Limits how long the connection attempt can take.
            _, writer = await asyncio.wait_for(
                asyncio.open_connection(ip, port),
                timeout=timeout
            )

            # Close the connection after confirming the port is open.
            writer.close()
            await writer.wait_closed()

            return port

        except (
            asyncio.TimeoutError,
            ConnectionRefusedError,
            OSError
        ):
            return None


# Scans all ports concurrently with a controlled connection limit.
async def scan_ports(ip, start_port, end_port, timeout, workers):
    # Limits the number of simultaneous connections.
    semaphore = asyncio.Semaphore(workers)

    # Creates an asynchronous task for each port.
    tasks = [
        asyncio.create_task(
            scan_port(
                ip=ip,
                port=port,
                timeout=timeout,
                semaphore=semaphore
            )
        )
        for port in range(start_port, end_port + 1)
    ]

    # Waits for all scanning tasks to finish.
    results = await asyncio.gather(*tasks)

    # Keeps only open ports and sorts them numerically.
    return sorted(
        port
        for port in results
        if port is not None
    )


# Controls the complete execution of the port scanner.
async def main():
    host = input("Host: ").strip()

    if not host:
        print("Invalid host.")
        return

    ip = resolve_host(host)

    if not ip:
        print("Could not resolve host.")
        return

    start_port = 1
    end_port = 1024

    # Lower values make the scanner faster,
    # but may miss slow connections.
    timeout = 0.1

    # Maximum number of simultaneous connections.
    workers = 500

    print()
    print(f"Target: {host}")
    print(f"IP: {ip}")
    print(f"Ports: {start_port}-{end_port}")
    print(f"Concurrent connections: {workers}")
    print()

    # Starts the timer before the scan.
    start_time = time.perf_counter()

    open_ports = await scan_ports(
        ip=ip,
        start_port=start_port,
        end_port=end_port,
        timeout=timeout,
        workers=workers
    )

    # Calculates the total scan duration.
    elapsed_time = time.perf_counter() - start_time

    if open_ports:
        print("Open ports:")

        for port in open_ports:
            print(f"  {port}/tcp - {get_service(port)}")
    else:
        print("No open TCP ports found.")

    print()
    print(f"Scan completed in {elapsed_time:.2f}s")


# Runs the scanner only when this file is executed directly.
if __name__ == "__main__":
    asyncio.run(main())
