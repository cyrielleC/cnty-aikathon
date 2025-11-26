# Weak Risk Signal Detector - Prototype

This document provides instructions on how to set up and run the project locally.

The project consists of two main parts:
-   A **backend** service built with Python (FastAPI, DSPy).
-   A **frontend** application built with React.

## Prerequisites

-   [Python](https://www.python.org/downloads/) (3.9 or newer)
-   [Node.js](https://nodejs.org/en/download/) and npm (comes with Node.js)
-   An [OpenRouter](https://openrouter.ai/) API key.

---

## 1. Backend Setup

The backend server handles the analysis logic.

### a. Install Dependencies

Navigate to the backend directory and install the required Python packages. It's recommended to use a virtual environment.

```bash
# Navigate to the backend directory
cd /home/cyrielle/Documents/projects/iackathon/backend

# Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

### b. Configure API Key

You need to provide your OpenRouter API key. Create a file named `.env` inside the `/backend` directory.

```
# /home/cyrielle/Documents/projects/iackathon/backend/.env

OPENROUTER_API_KEY="your-key-from-openrouter-ai"
```

Replace `"your-key-from-openrouter-ai"` with your actual key.

### c. Initialize the Database

Run the initialization script to create the `sql_app.db` file and populate it with the default templates from `templates.json`.

```bash
# Make sure you are in the /backend directory and your venv is active
python init_db.py
```

### d. Run the Server

Once the dependencies are installed and the database is initialized, you can start the FastAPI server.

```bash
# Make sure you are in the /backend directory
uvicorn main:app --reload
```

The backend API will be available at `http://localhost:8000`.

---

## 2. Frontend Setup

The frontend provides the user interface to interact with the backend.

### a. Install Dependencies

Open a **new terminal window**, navigate to the frontend directory, and install the Node.js packages.

```bash
# Navigate to the frontend directory
cd /home/cyrielle/Documents/projects/iackathon/frontend

# Install dependencies
npm install
```

### b. Run the Application

Start the React development server.

```bash
# Make sure you are in the /frontend directory
npm start
```

The frontend application will automatically open in your browser at `http://localhost:3000`.

---

## Usage

1.  Ensure both the backend and frontend servers are running.
2.  Open your browser to `http://localhost:3000`.
3.  Enter a physical address in the input field.
4.  Click the "Analyze Address" button to see the results.
