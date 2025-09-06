# DevContainer Example

This is a basic example of a development container (devcontainer) setup using VS Code and Docker. The container includes a Python development environment with FastAPI.

## What is a DevContainer?

A devcontainer is a containerized development environment that ensures consistent development setups across different machines and team members. It includes:

- **Consistent Environment**: Same tools, dependencies, and configurations for everyone
- **Isolation**: Your development environment doesn't interfere with your host system
- **Reproducibility**: Easy to share and recreate development environments
- **Pre-configured Tools**: VS Code extensions, linters, formatters, and more

## Prerequisites

Before using this devcontainer, make sure you have:

1. **Docker Desktop** installed and running
2. **VS Code** with the **Dev Containers extension** installed
3. **Git** (optional, for version control)

## Quick Start

1. **Clone or download this repository**
   ```bash
   git clone <your-repo-url>
   cd devcontainer
   ```

2. **Open in VS Code**
   ```bash
   code .
   ```

3. **Reopen in Container**
   - VS Code should prompt you to "Reopen in Container"
   - Or use `Ctrl+Shift+P` → "Dev Containers: Reopen in Container"

4. **Wait for container setup**
   - The container will build and install dependencies automatically
   - This may take a few minutes on first run

## What's Included

### Container Configuration (`.devcontainer/devcontainer.json`)
- **Base Image**: Python 3.11 development container
- **Features**: Git and GitHub CLI
- **VS Code Extensions**: Python, Pylance, Flake8, Black formatter
- **Port Forwarding**: Port 8000 for the web application
- **Post-create Command**: Automatically installs Python dependencies

### Custom Dockerfile (`.devcontainer/Dockerfile`)
- **Base**: Python 3.11 slim image
- **System Dependencies**: Git, curl, wget, vim, nano, build tools
- **User Setup**: Non-root user with sudo access
- **Python Tools**: pip, black, flake8, pylint, pytest, fastapi, uvicorn

### Example Application
- **FastAPI Web App** (`app.py`): Simple REST API with endpoints
- **Tests** (`test_app.py`): Unit tests using pytest
- **Dependencies** (`requirements.txt`): Python package requirements

## Usage

### Running the Application

Once inside the container, you can run the FastAPI application:

```bash
# Run the development server
python app.py

# Or using uvicorn directly
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

### API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check
- `POST /items/` - Create a new item
- `GET /items/{item_id}` - Get item by ID
- `GET /docs` - Interactive API documentation (Swagger UI)

### Running Tests

```bash
# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run specific test file
pytest test_app.py
```

### Code Formatting and Linting

```bash
# Format code with Black
black .

# Lint code with Flake8
flake8 .

# Lint code with Pylint
pylint app.py
```

## Customization

### Adding Dependencies

1. **Python packages**: Add to `requirements.txt`
2. **System packages**: Modify `.devcontainer/Dockerfile`
3. **VS Code extensions**: Update `.devcontainer/devcontainer.json`

### Environment Variables

Add environment variables to `.devcontainer/devcontainer.json`:

```json
{
  "containerEnv": {
    "MY_VAR": "value"
  }
}
```

### Port Forwarding

Add more ports to forward in `.devcontainer/devcontainer.json`:

```json
{
  "forwardPorts": [8000, 3000, 5432]
}
```

## Troubleshooting

### Container Won't Start
- Ensure Docker Desktop is running
- Check Docker logs: `docker logs <container-name>`
- Try rebuilding: `Ctrl+Shift+P` → "Dev Containers: Rebuild Container"

### Dependencies Not Installing
- Check `requirements.txt` syntax
- Verify internet connection
- Check container logs for pip errors

### VS Code Extensions Not Working
- Ensure extensions are listed in `devcontainer.json`
- Reload VS Code window: `Ctrl+Shift+P` → "Developer: Reload Window"

## File Structure

```
.
├── .devcontainer/
│   ├── devcontainer.json    # DevContainer configuration
│   └── Dockerfile          # Custom container setup
├── app.py                  # FastAPI application
├── test_app.py            # Unit tests
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Next Steps

- Explore the FastAPI documentation: https://fastapi.tiangolo.com/
- Learn more about devcontainers: https://containers.dev/
- Customize the container for your specific needs
- Add more features like databases, Redis, or other services

## Resources

- [Dev Containers Documentation](https://containers.dev/)
- [VS Code Dev Containers Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
