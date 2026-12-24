# Windows development setup

This project is developed on Windows with VS Code and GitHub Copilot. Use PowerShell for the commands below.

## Install prerequisites

1. Git for Windows
2. Visual Studio Code
3. GitHub Copilot extension in VS Code, signed in to your GitHub account
4. Node.js LTS (for the Next.js frontend as it is scaffolded)
5. Python 3.11 or newer (for the FastAPI backend)
6. Docker Desktop with the WSL 2 backend enabled

You do not need to run a Solana validator locally. The application will use a hosted Solana RPC/data provider.

## Clone the repository

```powershell
git clone https://github.com/divesharya/AI-Projects.git
cd AI-Projects/solana-ai-trading-terminal
code .
```

## Configure environment

```powershell
Copy-Item .env.example .env
```

Fill in provider credentials only when a task requires them. Never commit `.env`.

## Start local infrastructure

```powershell
docker compose up -d postgres redis
docker compose ps
```

This starts local PostgreSQL and Redis. It does not deploy anything to the cloud.

## Start the current API foundation

```powershell
cd services/api
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Open `http://localhost:8000/api/v1/health` and `http://localhost:8000/docs`.

If PowerShell blocks virtual-environment activation, use this for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Frontend status

The Next.js application has not yet been scaffolded. Do not expect `npm run dev` to work until the frontend foundation task creates `apps/web/package.json` and its app files.

## Stop local services

```powershell
docker compose down
```

To also delete local database data, use `docker compose down -v`. This is destructive and should not be used if you want to retain local data.
