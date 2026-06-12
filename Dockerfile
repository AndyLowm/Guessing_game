# 1. Use an official, lightweight Python blueprint as the base
FROM python:3.11-slim

# 2. Set the working directory inside the container's isolated hard drive
WORKDIR /app

# 3. Copy your local src folder from your Mac into the container's /app/src folder
COPY src/ ./src/

# 4. The command that runs automatically when the container boots up
CMD ["python3", "-m", "src.main.main"]