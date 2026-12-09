# Two-Tier Web Application – Flask & MySQL

A containerized two-tier web application built using Python Flask and MySQL, with Docker Compose for container orchestration and Jenkins for CI/CD automation.

## Project Overview

This project demonstrates how to develop, containerize, and deploy a web application using modern DevOps practices.

The application uses Flask as its presentation and application layer, while MySQL handles persistent data storage. Docker Compose manages the application and database containers.

Jenkins automates the CI/CD pipeline whenever new code is pushed to the GitHub repository.

## Architecture

```text
             Developer
                 |
                 v
              GitHub
                 |
           GitHub Webhook
                 |
                 v
               Jenkins
                 |
          Docker Compose
                 |
          +------+------+
          |             |
          v             v
      Flask App       MySQL DB
      Port 5000       Port 3306
          |             |
          +------>------+
                 |
            MySQL Volume
```

## Technologies Used

| Category | Technology |
|---|---|
| Backend | Python, Flask |
| Database | MySQL 8.4 |
| Containerization | Docker |
| Orchestration | Docker Compose |
| CI/CD | Jenkins |
| Version Control | Git & GitHub |
| Webhook Integration | GitHub Webhooks |
| Secure Tunnel | Cloudflare Tunnel |

## Key Features

- Flask-based web application.
- MySQL database integration.
- Add and retrieve messages from the database.
- Separate application and database containers.
- Docker Compose-based deployment.
- Persistent database storage using Docker volumes.
- Environment-based database configuration.
- Automated CI/CD pipeline using Jenkins.
- GitHub webhook integration for automatic pipeline triggers.

## Project Structure

```text
flask-mysql-two-tier/
│
├── app.py
├── templates/
│   └── index.html
├── Dockerfile
├── docker-compose.yaml
├── requirement.txt
├── Jenkinsfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Prerequisites

- Docker Desktop
- Git
- GitHub account
- Jenkins

## Run the Application Locally

**1. Clone the repository**

```bash
git clone <YOUR_REPOSITORY_URL>
cd flask-mysql-two-tier
```

**2. Create a `.env` file**

```env
MYSQL_HOST=db
MYSQL_USER=root
MYSQL_PASSWORD=example
MYSQL_DATABASE=flaskdb
```

**3. Build and start the containers**

```bash
docker compose up -d --build
```

**4. Verify running containers**

```bash
docker compose ps
```

**5. Access the application**

Open:

http://localhost:5000

## Database Persistence

The application uses a Docker named volume to persist MySQL data.

```bash
docker compose down
docker compose up -d
```

Previously stored data remains available because the database volume is retained.

## CI/CD Pipeline – Jenkins

The project uses Jenkins to automate the deployment workflow.

### Pipeline Stages

1. **Checkout:** Retrieve the latest source code from GitHub.
2. **Docker Check:** Verify Docker availability.
3. **Build:** Build application and database images using Docker Compose.
4. **Deploy:** Start the application and database containers using Docker Compose.

### Automated Trigger

GitHub Webhooks notify Jenkins whenever new code is pushed to the configured branch.

This removes the need to manually trigger Jenkins builds.

## Environment Variables

Database configuration is managed through environment variables instead of hardcoding credentials into the application.

**Important:** The `.env` file is excluded from Git using `.gitignore`. Configure the required environment variables or Jenkins credentials before deployment.

## Future Improvements

- Deploy the application on AWS.
- Implement monitoring using Prometheus and Grafana.
- Introduce Kubernetes for container orchestration.
- Integrate automated testing into the CI/CD pipeline.
- Implement infrastructure provisioning using Terraform.

## Author

Developed as a hands-on DevOps learning project to understand containerization, database integration, CI/CD automation, and deployment workflows.

