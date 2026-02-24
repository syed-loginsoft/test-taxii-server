# TAXII Server Testing

A Python script to test connectivity and data retrieval from TAXII 2.0 and 2.1 servers.

## Prerequisites

- Python 3.8+
- `uv` package manager

## Installation

```bash
# Install dependencies
uv sync
```

## Setup

1. Set environment variables for the TAXII server you want to test:

```bash
export TAXII_SERVER="https:/taxii-servier-url.com/taxii/"
export TAXII_USER="your_api_key"
export TAXII_PASS="your_api_key"
```

## Running

```bash
# Run with uv
uv run main.py
```

## What It Tests

- Server discovery and connectivity
- API root enumeration
- Collection discovery
- Object retrieval
- Manifest retrieval
- Tests both TAXII 2.0 and 2.1 specifications

## Output

The script outputs results for both TAXII versions, including:
- Server title and connection status
- Number of API roots and collections found
- Object and manifest counts for each collection
- Any errors encountered
