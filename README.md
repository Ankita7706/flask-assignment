
# Flask Assignment - Python Application

## 1. Project Description

This project is a simple Python Flask web application.
It demonstrates the use of Python, Flask, Git, GitHub,
Docker, and container management.

The application contains:
- Home page
- About page
- Contact page
- Health check endpoint

## 2. Technologies Used

- Python
- Flask
- Git
- GitHub
- Docker

## 3. Project Structure

flask-assignment/
|
|-- app.py
|-- requirements.txt
|-- Dockerfile
|-- .gitignore
|-- README.md

## 4. Prerequisites

Install the following software:
- Python
- Git
- Docker Desktop
- Visual Studio Code

## 5. Running the Application Locally

Create a virtual environment:

python -m venv venv

Activate it:

.\venv\Scripts\Activate

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open in browser:

http://localhost:5000

## 6. Git Commands Used

Initialize repository:

git init

Configure username:

git config --global user.name "Your Name"

Configure email:

git config --global user.email "your-email@example.com"

Check status:

git status

Stage files:

git add .

Commit changes:

git commit -m "Initial commit"

Add remote:

git remote add origin REPOSITORY_URL

Push main branch:

git push -u origin main

Create feature branch:

git checkout -b feature-contact

Push feature branch:

git push -u origin feature-contact

Pull latest changes:

git pull origin main

## 7. Docker Commands Used

Build Docker image:

docker build -t flask-assignment:v1 .

View images:

docker images

Run container:

docker run -d -p 5000:5000 --name flask-container flask-assignment:v1

View running containers:

docker ps

View all containers:

docker ps -a

View logs:

docker logs flask-container

Stop container:

docker stop flask-container

Restart container:

docker restart flask-container

Remove container:

docker rm flask-container

## 8. Testing the Application

Test the following URLs:

Home:
http://localhost:5000/

About:
http://localhost:5000/about

Contact:
http://localhost:5000/contact

Health:
http://localhost:5000/health

## 9. Conclusion

The project successfully demonstrates Python application
development, Git version control, GitHub collaboration,
pull request merging, Docker image creation, and
container execution and management.
