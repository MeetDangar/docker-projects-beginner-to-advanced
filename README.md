🐳 Docker Projects for Beginners to Advanced

Welcome to my collection of 6 hands-on Docker projects — built step-by-step to understand containers, images, Dockerfiles, and Docker Compose.
Each folder is an independent project that demonstrates a specific concept used in real DevOps workflows.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

📁 Project List

| No. | Project Name                      | Description                                                                             |
| --- | --------------------------------- | --------------------------------------------------------------------------------------- |
| 1️⃣ | **Ubuntu SSH Container**          | A simple Ubuntu image with SSH access — demonstrates container basics and port mapping. |
| 2️⃣ | **Apache Static Website**         | Serve static HTML pages using Apache HTTP server inside a container.                    |
| 3️⃣ | **Nginx Static Website**          | Host a static website using Nginx with a custom configuration.                          |
| 4️⃣ | **Flask App (Python)**            | Run a lightweight Flask web app containerized with dependencies in a Dockerfile.        |
| 5️⃣ | **Node.js App (Express)**         | A basic Express web app containerized using Node and npm.                               |
| 6️⃣ | **WordPress with Docker Compose** | A multi-container setup using Docker Compose (WordPress + MySQL).                       |

--------------------------------------------------------------------------------------------------------------------------------------------------------------------


⚙️ How to Run
🧩 For Single-Container Projects

Go inside any project folder (example: Flask app) and run:
cd 4_flask_app
docker build -t flask-app .
docker run -d -p 5000:5000 flask-app

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

🧱 For Multi-Container Projects (Docker Compose)

Example: WordPress + MySQL
cd 6_wordpress_compose
docker compose up -d

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

📦 Skills Demonstrated :

Building Docker images using Dockerfiles
Managing containers with Docker CLI
Serving static web apps using Apache/Nginx
Running Python Flask and Node.js Express apps in containers
Using Docker Compose for multi-container environments
Port mapping, volumes, and environment variables

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

🧠 Learning Outcome :

By completing these projects, I gained practical understanding of:
Containerization fundamentals
Application isolation
Image optimization
Deployment workflow basics used in DevOps pipelines

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

🚀 Next Steps

I’ll soon extend this repo with:
CI/CD pipeline integration (GitHub Actions)
Kubernetes deployment examples
Monitoring containers using Docker stats and Prometheus

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

👨‍💻 Author

Meet Dangar DevOps & Cloud Enthusiast


