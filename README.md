
Containerized DevOps Monitoring Dashboard

A real-time system monitoring dashboard built with Flask, Redis and Docker. It tracks CPU usage, memory usage, uptime and incoming requests, and shows live charts with Chart.js. The project is containerized with Docker Compose and tested and built automatically with GitHub Actions.

<img width="1891" height="973" alt="image" src="https://github.com/user-attachments/assets/8b265fd8-cf32-4438-b23a-698f5d58982a" />

Features
Real-time CPU and memory monitoring
Uptime and request counter (stored in Redis)
Request log tracking
System health indicator
Login-protected dashboard
Docker Compose setup: one command starts the app and Redis
Automated CI/CD pipeline with GitHub Actions
Tech Stack
Area	Tools
Backend	Python, Flask
Data store	Redis
Frontend	HTML, CSS, JavaScript, Chart.js
Containers	Docker, Docker Compose
CI/CD	GitHub Actions
Getting Started

Requirements: Docker and Docker Compose.

Clone the repository:
bash
git clone https://github.com/bhavana-ellur/devops-dashboard.git
cd devops-dashboard
Configure the login. Credentials are read from environment variables and are not stored in the code. Create a file named .env in the project folder:
<VARIABLE_NAME_FOR_USERNAME>=your_username
<VARIABLE_NAME_FOR_PASSWORD>=your_password

Build and start everything:
bash
docker-compose up --build
Open http://localhost:5000 and log in with the credentials you chose.
CI/CD

A GitHub Actions workflow runs on every push (see .github/workflows). It:


installs the dependencies
builds the Docker image
reports pass or fail on the commit
Project Structure
devops-dashboard/
├── app.py               # Flask application
├── templates/           # HTML templates
├── Dockerfile           # Image for the Flask app
├── docker-compose.yml   # Runs the app together with Redis
├── requirements.txt     # Python dependencies
└── .github/workflows/   # CI/CD pipeline
What I Learned
Containerizing a multi-service app (Flask and Redis) with Docker Compose
Keeping credentials out of source code with environment variables
Setting up a CI/CD pipeline with GitHub Actions
Building a live metrics dashboard with Flask and Chart.js
Author

Bhavana Ellur GitHub: @bhavana-ellur


