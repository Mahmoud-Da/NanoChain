# NanoChain: A Simple Blockchain

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-000000.svg?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Pipenv](https://img.shields.io/badge/pipenv-managed-green.svg)](https://pipenv.pypa.io/en/latest/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

This project is a simple, educational implementation of a blockchain using Python and Flask. It provides a foundational understanding of how blockchains work, including concepts like blocks, chains, proof-of-work, and immutability. The entire application is containerized with Docker for easy setup and deployment.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation & Setup](#installation--setup)
- [How to Use](#how-to-use)
  - [API Endpoints](#api-endpoints)
- [Running Your Project with Docker](#running-your-project-with-docker)
  - [Building and Running](#building-and-running)
  - [Interacting with the Container](#interacting-with-the-container)
  - [Stopping the Application](#stopping-the-application)
- [Future Improvements](#future-improvements)
- [License](#license)

## Features

- **Core Blockchain Logic**: Implements the basic structure of a block and the chain that links them.
- **Proof-of-Work Algorithm**: A simple consensus mechanism to secure the blockchain and validate new blocks.
- **RESTful API**: Exposes endpoints to mine new blocks, retrieve the full chain, and validate its integrity.
- **Modular Architecture**: Code is separated into logical components (blockchain logic, API routes, configuration) for clarity and maintainability.
- **Dockerized Environment**: Comes with a `Dockerfile` and `docker-compose.yml` for a reproducible and isolated environment.
- **Reproducibility**: Uses `Pipfile` and `Pipfile.lock` to ensure a consistent development environment.

## Project Structure

```
/NanoChain
|-- src/                        # Main application package
|   |-- __init__.py             # Initializes the Flask app (App Factory)
|   |-- blockchain.py           # Contains the core Blockchain class and its logic
|   |-- routes.py               # Defines the API endpoints
|-- .gitignore                  # Files to be ignored by Git
|-- config.py                   # Central configuration file
|-- main.py                      # Entry point to run the Flask application
|-- Dockerfile                  # Instructions to build the Docker image
|-- docker-compose.yml          # Defines the Docker service
|-- Pipfile                     # Lists project dependencies for pipenv
|-- Pipfile.lock                # Locks dependency versions for reproducibility
|-- LICENSE                     # Project's Apache 2.0 License
└── README.md                   # You are here!
```

## Getting Started

### Prerequisites

- Python 3.13 or higher
- [pipenv](https://pipenv.pypa.io/en/latest/installation/) to manage dependencies.
- [Docker](https://www.docker.com/products/docker-desktop/) and [Docker Compose](https://docs.docker.com/compose/install/).

### Installation & Setup

The recommended way to run this project is by using Docker, as it handles all dependencies and setup automatically.

1.  **Clone the repository:**

    ```bash
    git clone <your-repo-url>
    cd NanoChain
    ```

2.  **Build and run the container:**
    Use Docker Compose to build the image and start the service in the background.
    ```bash
    docker compose up --build -d
    ```
    The NanoChain API is now running and accessible on `http://localhost:5001`.

## How to Use

Once the application is running, you can interact with it using any API client (like Postman, Insomnia) or a command-line tool like `curl`.

### API Endpoints

#### 1. Get the Full Blockchain

Retrieves the entire blockchain, including all blocks and its current length.

- **URL**: `/get_chain`
- **Method**: `GET`
- **Example Request** (`curl`):
  ```bash
  curl http://localhost:5001/get_chain
  ```
- **Success Response (200 OK)**:
  ```json
  {
    "chain": [
      {
        "index": 1,
        "previous_hash": "0",
        "proof": 1,
        "timestamp": "2025-10-27 10:30:00.123456"
      }
    ],
    "length": 1
  }
  ```

#### 2. Mine a New Block

Finds a new proof (proof-of-work), creates a new block, and adds it to the chain.

- **URL**: `/mine_block`
- **Method**: `GET`
- **Example Request** (`curl`):
  ```bash
  curl http://localhost:5001/mine_block
  ```
- **Success Response (200 OK)**:
  ```json
  {
    "message": "Congratulations, you just mined a block!",
    "index": 2,
    "timestamp": "2025-10-27 10:31:05.654321",
    "proof": 533,
    "previous_hash": "0000e3f8c1b2a5d..."
  }
  ```

#### 3. Check if the Blockchain is Valid

Validates the entire chain by checking the hashes and proofs of each block.

- **URL**: `/is_valid`
- **Method**: `GET`
- **Example Request** (`curl`):
  ```bash
  curl http://localhost:5001/is_valid
  ```
- **Success Response (200 OK)**:
  ```json
  {
    "message": "All good. The Blockchain is valid."
  }
  ```

## Running Your Project with Docker

This project is configured to run seamlessly inside a Docker container.

### Prerequisites

- **Docker**: Ensure Docker Desktop (for Mac/Windows) or Docker Engine (for Linux) is installed and running.
- **Docker Compose**: Included with Docker Desktop. For Linux, you might need to install it separately.

### Building and Running

1.  **Build the Image & Run the Container**
    The `docker-compose up` command orchestrates the entire process. The `--build` flag ensures the image is built from the `Dockerfile`, and `-d` runs it in detached mode.

    ```bash
    docker compose up --build -d
    ```

2.  **Verify the Container is Running**
    You can check the status of your running containers with:

    ```bash
    docker ps
    ```

    You should see a container named `nano-chain` running and forwarding port `5001` to `5000`.

3.  **Access the container**

    ```bash
    docker compose exec app bash
    ```

4.  **Run the main script**

    ```bash
    python3 main.py
    ```

5.  **Open Postman and create a new request**

    - Open Postman on your computer.
    - Click **New → HTTP Request**.
    - Select the request type as `GET`.
    - Enter the URL of your Flask endpoints.

      - Example for mining a block:

        ```
        http://localhost:5001/mine_block
        ```

      - Example for getting the blockchain:

        ```
        http://localhost:5001/get_chain
        ```

      - Example for checking validity:

        ```
        http://localhost:5001/is_valid
        ```

6.  **Send the request and check the response**

    - Click **Send** in Postman.
    - You should see a JSON response similar to what your Flask routes return.

      - For `/mine_block` you’ll get something like:

        ```json
        {
          "message": "Congratulations, you just mined a block!",
          "index": 2,
          "timestamp": "2025-10-05T11:00:00",
          "proof": 35293,
          "previous_hash": "0000abc123..."
        }
        ```

      - For `/get_chain` you’ll get the full blockchain.
      - For `/is_valid` you’ll see whether the chain is valid.

> Make sure the container is running and the ports are mapped correctly (`5001:5001` in your docker-compose.yml) so Postman can reach the endpoints from your host machine.

### Interacting with the Container

- **Viewing Logs:**
  To see the output from the Flask application inside the container:

  ```bash
  docker compose logs -f
  ```

- **Accessing a Shell Inside the Container:**
  For debugging, you can get an interactive shell inside the running container:
  ```bash
  docker compose exec app bash
  ```
  This will place you inside the `/app` directory, where you can run commands.

### Stopping the Application

To stop and remove the containers defined by Docker Compose:

```bash
docker compose down
```

## Future Improvements

- **Add Transactions**: Modify the block structure to include a list of transactions, making the blockchain useful for more than just demonstrating proof-of-work.
- **Decentralized Network**: Implement a network of nodes where chains can be synchronized and consensus is reached across multiple participants.
- **Wallet and Signatures**: Add the ability to create cryptographic key pairs (wallets) and sign transactions.
- **Enhanced Testing**: Write comprehensive unit and integration tests for the blockchain logic and API endpoints.
- **Web Interface**: Create a simple front-end to visualize the blockchain and interact with the API.

## License

This project is licensed under the Apache License, Version 2.0. See the [LICENSE](LICENSE) file for details.
