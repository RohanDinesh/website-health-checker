# Website Health Checker

A simple Python CLI tool packaged with Docker to check the health of websites.

## Features
- Checks HTTP Status Code
- Measures Response Latency
- Validates DNS Resolution

## Usage with Docker (Recommended)
1. `docker build -t sitecheck .`
2. `docker run --rm sitecheck https://example.com`

## Usage with Python
1. `pip install requests`
2. `python sitecheck.py https://example.com`
