# Expense agent starter

A starter app for a tutorial on building an expense tracking agent with Python and MongoDB. The Django page is ready. You write the agent in three files: `tracker/db.py`, `tracker/tools.py`, and `tracker/agent.py`.

This app is for local, single-user learning. It has no login, and its settings aren't safe to deploy.

## Prerequisites

- Python 3.12 or later
- [Ollama](https://ollama.com/download), with the `qwen3:4b-instruct` model (a 2.5 GB download)
- A MongoDB Atlas cluster, such as a free cluster, with your IP address on its access list

## Set up

1. Fork this repository, then clone your fork:

   ```bash
   git clone https://github.com/<YOUR-USERNAME>/expense-agent-starter.git
   ```

2. Enter the folder:

   ```bash
   cd expense-agent-starter
   ```

3. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   On Windows, activate it with `venv\Scripts\activate`.

4. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Download the model:

   ```bash
   ollama pull qwen3:4b-instruct
   ```

6. Copy the example environment file, then add your Atlas connection string to `.env`:

   ```bash
   cp .env.example .env
   ```

7. Start the server:

   ```bash
   python manage.py runserver
   ```

Open <http://127.0.0.1:8000/>. Until you build the agent, it replies that it isn't connected.
