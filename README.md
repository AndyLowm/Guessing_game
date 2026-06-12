# Containerized OOP Number Guessing Game

A production-grade, object-oriented Number Guessing Game built in Python. Designed using clean software architecture patterns (Dependency Injection and Separation of Concerns) and fully containerized with Docker.

## How to Run with Docker

You do not need Python installed on your machine to run this game. You only need Docker Desktop.

### 1. Build the Image
Navigate to the root directory and build the frozen environment:
```bash
docker build -t guessing-game .
```

### 2. Run Interactively with Local Storage
Launch the game into an interactive container. This command uses a Volume Mount to ensure your save profiles persist directly on your host machine inside `src/game_data`:

```bash
docker run -it -v "\$(pwd)/src/game_data:/app/src/game_data" guessing-game
```