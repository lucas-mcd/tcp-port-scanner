# TCP Port Scanner

A lightweight and asynchronous TCP port scanner developed in Python for studying network fundamentals and cybersecurity.

The scanner resolves a hostname to an IPv4 address and attempts TCP connections across a configurable range of ports, identifying which ports are open.

## Features

- IPv4 hostname resolution
- TCP port scanning
- Asynchronous connections
- Concurrent scanning
- Controlled connection limit
- Configurable timeout
- Basic service identification
- Scan execution time
- No external dependencies

## Technologies

- Python 3
- asyncio
- socket
- time

All modules used in this project are part of Python's standard library.

## How It Works

The scanner follows these steps:

Host
 ↓
DNS Resolution
 ↓
IPv4 Address
 ↓
Port Range
 ↓
TCP Connection Attempts
 ↓
Open Port Detection
 ↓
Service Identification
 ↓
Results

### DNS Resolution

The hostname is resolved to an IPv4 address using Python's socket module.

### TCP Port Scanning

The scanner attempts to establish a TCP connection with each port in the configured range.

If the connection succeeds, the port is considered open.

### Asynchronous Scanning

The scanner uses asyncio to perform multiple connection attempts concurrently instead of waiting for each port to finish before starting the next one.

A semaphore controls the maximum number of simultaneous connections.

### Timeout

Each connection attempt has a configurable timeout.

This prevents the scanner from waiting indefinitely for ports that do not respond.

### Service Identification

When an open port is found, the scanner attempts to identify the service commonly associated with that TCP port.

## Configuration

The scanning parameters can be configured directly in scan.py:

start_port = 1
end_port = 1024

timeout = 0.2
workers = 500

### Port Range

Defines which ports will be scanned.

### Timeout

Defines how long the scanner waits for a connection.

A lower value can make the scan faster, but may cause slow connections to be missed.

### Concurrent Connections

Defines the maximum number of simultaneous connection attempts.

## Installation

No external dependencies are required.

Make sure Python 3 is installed:

python --version

Clone the repository:

git clone <repository-url>
cd <repository-directory>

## Usage

Run the scanner with:

python scan.py

Enter a hostname or IPv4 address when prompted.

The scanner will display the target information and the discovered open ports.

## Project Structure

tcp-port-scanner/
│
├── scan.py
├── README.md
└── .gitignore

## Learning Objectives

This project was developed to practice:

- TCP/IP fundamentals
- Network sockets
- DNS resolution
- TCP ports
- TCP connections
- Connection timeouts
- Asynchronous programming
- Concurrent I/O
- Basic network reconnaissance
- Network performance optimization

## Security Notice

This project was developed for educational purposes and authorized security testing.

Only scan systems, networks, and applications that you own or have explicit permission to test.