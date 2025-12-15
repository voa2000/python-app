# Backstage python-app
This repo is hosting a sample python template for backstage.
Software to be used in project.
- Backstage 
- Docker
- Kubernates
- Git
- ArgoCD
- Python 3 with Flask and PIP

Backstage is an Independent Development Environment IDP

It automates Platform Engineer Processor which the list below:
1. Repo creation
2. Pipeline creation
3. Image build and push to repo
4. Infrastructure creation
5. Application Deployment
6. Endpoint configuration

## Flask App
Using sample code from here - https://www.geeksforgeeks.org/python/flask-creating-first-simple-application/
APIs with JSON - https://flask.palletsprojects.com/en/stable/quickstart/
### pip3 install -r requirements.txt
### Application endpoint locally - http://127.0.0.1:5000/api/v1/details

Docker
Create image - docker build -t python-app:v1 .
Run container - docker run -p 8080:5000 python-app:v1
Access container to check end point - docker exec -it >container-ip or name sh
Add curl to container -  apk add curl
curl http://127.0.0.1/:5000/api/v1/healthz


### Using KIND to create a K8s Cluster to deploy application
