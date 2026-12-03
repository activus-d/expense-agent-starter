# Expense Tracking Agent Starter

The starter project for a tutorial on building an expense tracking agent with Django and MongoDB. It holds the Django setup the tutorial doesn't teach. You add the MongoDB connection, the model, the forms, the agent, the views, and the page template.

The project was created from MongoDB's Django project template, so its models use `ObjectId` primary keys. The `tracker` app is already registered, and `tracker/templates/tracker/base.html` holds the page layout and styles.

The completed app is in the [expense-tracking-agent](https://github.com/activus-d/expense-tracking-agent) repository.

This app is for local, single-user learning. It has no login, and its settings aren't safe to deploy.

## Prerequisites

- Python 3.12 or later
- [Ollama](https://ollama.com/download), with the `qwen3:4b-instruct` model (a 2.5 GB download)
- A MongoDB Atlas cluster, such as a free cluster, with your IP address on its access list

## Set Up

1. Clone the repository and enter the folder:

   ```bash
   git clone https://github.com/activus-d/expense-agent-starter.git
   cd expense-agent-starter
   ```

   To keep your own copy on GitHub, click **Use this template** on the repository page instead, then clone your new repository.

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   On Windows, activate it with `venv\Scripts\activate`.

3. Install the packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the server:

   ```bash
   python manage.py runserver
   ```

Open <http://127.0.0.1:8000/>. Until you add the app's views, Django shows its default welcome page.
