# Development Setup

## Prerequisites

- Git
- Python 3.12
- Node.js and npm
- PostgreSQL

## Clone Repository

git clone https://github.com/SATISHMANEDDY/city-computers.git

cd city-computers/CityComputers-AI

## Backend Setup

python -m venv .venv

source .venv/Scripts/activate

pip install -r requirements.lock

## Frontend Setup

cd frontend

npm ci

npm run dev

## Database Configuration

Configure PostgreSQL using the project's environment settings.

Never commit database passwords or API keys.

## Development Guidelines

- Install dependencies before starting development.
- Test changes before committing.
- Use descriptive commit messages.
- Keep credentials outside version control.

## Troubleshooting

- Verify Python and Node.js versions.
- Check PostgreSQL connectivity.
- Verify required environment variables.
- Check application logs for errors.
