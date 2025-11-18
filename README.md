# Printer FTP

Simple FTP server application for file sharing with printers and other devices.

## Features

- Single user FTP server
- Easy configuration via environment variables
- Full file permissions support (read, write, delete, append, etc.)

## Requirements

- Python 3.14 or higher

## Installation

```bash
# Using uv
uv sync

# Or using pip
pip install -r requirements.txt
```

## Configuration

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` file to set environment variables:
```env
FTP_USER_ID=your_username
FTP_PASSWORD=your_password
FTP_FILE_PATH=/path/to/shared/directory
FTP_PORT=21
```

### Environment Variables

- `FTP_USER_ID`: User ID for FTP server access (required)
- `FTP_PASSWORD`: FTP server password (required)
- `FTP_FILE_PATH`: Directory path to share via FTP (required)
- `FTP_PORT`: FTP server port (default: 21)

## Usage

```bash
python main.py
```

Once the server starts, it will accept FTP connections on `0.0.0.0:{FTP_PORT}`.

## Connecting with FTP Client

```bash
# From command line
ftp localhost

# Or use FTP clients like FileZilla
# Host: localhost (or server IP)
# Port: 21 (or configured port)
# Username: FTP_USER_ID from .env
# Password: FTP_PASSWORD from .env
```

## Dependencies

- [pyftpdlib](https://github.com/giampaolo/pyftpdlib) - Python FTP server library
- [python-dotenv](https://github.com/theskumar/python-dotenv) - Environment variable management

## License

MIT
