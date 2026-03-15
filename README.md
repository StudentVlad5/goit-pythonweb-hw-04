# Asynchronous File Sorter (Dockerized)

A high-performance Python utility that recursively scans a source directory and organizes files into subfolders based on their file extensions. Built with `asyncio` for non-blocking I/O operations and containerized with Docker for consistent deployment.

## Features

- **Asynchronous Processing:** Utilizes `asyncio` and `aiopath` to handle multiple file operations concurrently, making it efficient for large datasets.
- **Recursive Sorting:** Automatically traverses through nested directories to find all files.
- **Dockerized Environment:** Fully containerized to avoid "it works on my machine" issues.
- **Environment Configuration:** Supports `.env` files for easy path management.
- **Robust Logging:** Detailed logs for tracking successful copies and handling errors.

## Technical Stack

- **Language:** Python 3.11
- **Libraries:** `aiopath`, `aiofiles`, `shutil` (run in threads)
- **Containerization:** Docker & Docker Compose
- **Environment:** Compatible with Linux, macOS, and Windows (PowerShell/Git Bash)

## Project Structure

```text
├── main.py              # Main asynchronous logic
├── Dockerfile           # Docker image configuration
├── docker-compose.yml   # Multi-container/Volume orchestration
├── .env                 # Path configurations
├── requirements.txt     # Python dependencies
└── source_folder/       # (Optional) Local source directory
```

## Setup & Installation

1. Configure Environment Variables
   Create a .env file in the root directory:

```
SOURCE_FOLDER=/data/source
OUTPUT_FOLDER=/data/output
```

2. Configure Volumes
   In docker-compose.yml, map your local Windows/Linux paths to the container paths:

YAML

```
services:
file-sorter:
build: .
volumes: - "D:/Your/Source/Path:/data/source" - "D:/Your/Output/Path:/data/output"
```

## Usage

Using Docker Compose (Recommended)
To build and run the sorter:

```
# Note: Use MSYS_NO_PATHCONV=1 if running on Git Bash (Windows)
MSYS_NO_PATHCONV=1 docker-compose up --build
```

Using Docker Run

```
docker build -t file-sorter .
docker run --env-file .env \
 -v "D:/Source:/data/source" \
 -v "D:/Output:/data/output" \
 file-sorter
```

## Troubleshooting (Windows & Git Bash)

If you are using Git Bash (MINGW64) and the output folder remains empty even though logs show "Copied":

Path Conversion: Git Bash may incorrectly transform paths like /data/source. Always prefix your command with MSYS_NO_PATHCONV=1.

Docker Desktop Settings: Ensure your Drive (e.g., D:) is shared in Docker Desktop > Settings > Resources > File Sharing.

Volume Verification: Run the following to check if files exist inside the container:
docker-compose run --rm file-sorter ls -R /data/output

## License

This project is open-source and available under the MIT License.
