# dict-app

A Python project managed with **uv**.

## Project Structure

```text
dict-app/
├── .venv/               # Virtual environment
├── src/                 # Application source code
├── .gitignore           # Ignored files and directories
├── .python-version      # Pinned Python version
├── pyproject.toml       # Project metadata and dependencies
├── README.md            # Project documentation
└── uv.lock              # Locked dependency versions
```

## Prerequisites

- **Python** (version specified in `.python-version`)
- **[uv](https://docs.astral.sh/uv/)** package manager

## Setup (PowerShell)

### 1. Enter the project directory

```powershell
cd D:\Python\dict-app
```

### 2. Sync dependencies and set up `.venv`

```powershell
uv sync
```

*(To activate the virtual environment manually, run:)*

```powershell
.venv\Scripts\Activate.ps1
```

## Running the Project

Run a Python script inside `src/` using `uv`:

```powershell
uv run .\src\dict_app\<your_script>.py
```

*(If your project defines an entry-point script in `pyproject.toml`, you can also run it directly with `uv run dict-app`.)*

## Adding Dependencies

To add a new package to the project:

```powershell
uv add <package-name>
```

## Code Formatting

Run **Ruff** (standard PEP 8 formatting) via `uvx`:

```powershell
uvx ruff format .
```

Or run **YAPF** if you prefer custom formatting rules in `pyproject.toml`:

```powershell
uvx yapf -i -r .
```
