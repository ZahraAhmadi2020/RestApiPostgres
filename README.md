Support Chat Messenger by Zahra Ahmadi
A two-way support chat application with a REST API, PostgreSQL database, and a modern web client, all containerized with Docker. 

Two-way chat: Send messages as "User" or "Agent" via a dropdown.
Chat-like UI: Messages displayed as bubbles (User: right/blue, Agent: left/gray).
Messages stored in PostgreSQL with sender and timestamp.
Modern design with custom CSS for a professional look.
Input fields clear after sending messages.
Dockerized for easy deployment.

Prerequisites

Docker Desktop (v4.20+ recommended for macOS M1)
Python 3.9+ (optional, for local development)
VS Code (recommended for editing)

Project Structure

api/: FastAPI server with REST endpoints
client/: Web client (HTML/CSS/JS)
database/: SQL migrations for PostgreSQL
docker-compose.yml: Orchestrates API, client, and database
.env.example: Sample environment variables

Setup Instructions

Clone the repository:git clone https://github.com/ProgramIngeneering2024/Practice401
cd "Practice401/АхмадиЗахра"


Create .env from .env.example:cp .env.example .env


Build and start services:docker-compose up --build -d



API Endpoints

POST /records: Create a new messagecurl -X POST http://localhost:8000/records \
  -H "Content-Type: application/json" \
  -d '{"title": "Hello", "payload": {"text": "My first message"}, "sender": "User"}'


GET /records: List all messagescurl http://localhost:8000/records


GET /records/{id}: Get a message by IDcurl http://localhost:8000/records/<uuid>


GET /health: Check server statuscurl http://localhost:8000/health



Accessing the App

Swagger UI: Open http://localhost:8000/docs to explore the API.
Web Client: Open http://localhost:8080.
Select "User" or "Agent" from the dropdown.
Enter a title (e.g., "My Issue") and message (e.g., "Hello!").
Click "Send". Fields clear, and the message appears as a chat bubble.


Database: Connect to PostgreSQL:docker-compose exec db psql -U postgres -d messenger

In psql:\dt  -- List tables
SELECT * FROM records ORDER BY created_at;  -- View messages
\q  -- Exit



Troubleshooting

Button not sending: Open browser console (F12 > Console) for errors. Ensure API is running (http://localhost:8000/health).
Fields not clearing: Fixed in script.js to clear inputs after successful send.
CORS issues: Fixed with broad CORS in app.py.
"project name must not be empty": Fixed with name: ahmadi-messenger in docker-compose.yml.
Port conflicts: Change ports in docker-compose.yml if 8080/8000 are in use (e.g., to 8081/8001).
macOS M1 issues: Uses postgres:15-alpine for compatibility.

Development Notes

Built with FastAPI, PostgreSQL, and Nginx.
Uses UUID for message IDs and TIMESTAMPTZ for timestamps.
Custom CSS for chat bubbles and modern UI.
Supports two-way chat with User/Agent roles.
Ready for GitHub as a portfolio project.
 ## Hot Reload Development
- Edit `api/app.py` in VS Code – Uvicorn auto-reloads with `--reload` (check logs for "Detected change").
- Edit client files – Changes reflect in browser instantly via volume mount.
- Restart only API if needed: `docker-compose restart api`.
- Use Dev Containers in VS Code for in-container editing (install extension).
- For M1/macOS: `WATCHFILES_FORCE_POLLING=true` enables reliable file watching.