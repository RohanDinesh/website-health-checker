#!/usr/bin/env python3
import warnings; warnings.filterwarnings("ignore") # ADD THIS LINE

"""
Website Health Checker (sitecheck)
A CLI tool to check the health of a website by verifying HTTP status, latency, and DNS resolution.
"""

import argparse
import requests
import socket
import time

def resolve_dns(hostname):
    """Resolve a hostname to its IP address."""
    try:
        ip_address = socket.gethostbyname(hostname)
        return ip_address, None
    except socket.gaierror as e:
        return None, f"DNS Resolution Failed: {e}"

def check_website(url):
    """Check the HTTP status and latency of a URL."""
    try:
        start_time = time.time()
        response = requests.get(url, timeout=10, allow_redirects=True)
        end_time = time.time()

        latency_ms = round((end_time - start_time) * 1000, 2)  # Convert to milliseconds
        return response.status_code, latency_ms, None

    except requests.exceptions.RequestException as e:
        return None, None, f"HTTP Request Failed: {e}"

def main():
    # Set up command-line argument parsing
    parser = argparse.ArgumentParser(description='Check the health of a website.')
    parser.add_argument('url', help='The URL of the website to check (e.g., https://google.com)')
    args = parser.parse_args()

    url = args.url
    print(f"Checking: {url}")
    print("=" * 50)

    # 1. DNS Resolution Check
    hostname = url.split('//')[-1].split('/')[0]  # Simple extraction of hostname from URL
    ip, dns_error = resolve_dns(hostname)

    if dns_error:
        print(f"[FAIL] {dns_error}")
        return  # Exit early if DNS fails
    else:
        print(f"[OK]   DNS Resolution: {hostname} -> {ip}")

    # 2. HTTP Status and Latency Check
    status_code, latency, http_error = check_website(url)

    if http_error:
        print(f"[FAIL] {http_error}")
    else:
        status_emoji = "✅" if status_code < 400 else "❌"
        print(f"{status_emoji}   HTTP Status: {status_code}")
        print(f"[OK]   Latency: {latency} ms")

    print("=" * 50)

if __name__ == '__main__':
    main()