2. 
docker --version
docker info
docker pull nginx:latest
docker run -d --name web-test -p 8081:80 nginx:latest
docker ps
docker logs web-test

Image is a static read only blueprint while a container is a live instance of the image.

3.
docker pull python:3.12-slim
docker pull nginx:alpine
docker images
docker pull python:3.12
docker images python
docker images --digests
docker pull python@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

Update to the image causes unpredictability of the deployment and causes inconsistencies.

4.
docker build -t hello-app:v1 
docker run -d --name hello-app-v1 -p 5000:5000 hello-app:v1
curl http://localhost:5000
docker build -t hello-app:v2
docker run -d --name hello-app-v1 -p 5000:5000 hello-app:v2
docker images

5.
docker volume create hello-data
docker volume inspect hello-data
docker run -d --name hello-volume-1 -p 5001:5000 -v hello-data:/data hello-app:v2
curl http://localhost:5001
docker stop hello-volume-1
docker rm hello-volume-1
docker run -d --name hello-volume-2 -p 5001:5000 -v hello-data:/data hello-app:v2
curl http://localhost:5001

Bind mounts are local host file while volumes are held by Docker.

6.
docker network create --driver bridge hello-net
docker run -d --name web1 --network hello-net hello-app:v2
docker run -d --name web2 --network hello-net hello-app:v2
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
docker stop web1 web2
docker rm web1 web2
docker run -d --name web1 --network bridge hello-app:v2
docker run -d --name web2 --network bridge hello-app:v2
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"

hello-net is a custom brige network which provides IP address resolution.

7.
docker compose config
docker compose up -d --build
docker compose ps

8.
minikube start --driver=docker
minikube status
kubectl cluster-info
kubectl get nodes 
kubectl get pods -A
kubectl create namespace capstone

API Server : Central hub for the cluster
Scheduler : Binds unscheduled pods to nodes
etcd : Stores the key-value pairs
Kubelet : Agent that runs on each node

9.
kubectl apply -f deployment.yaml
kubectl get deployments
kubectl apply -f service.yaml
kubectl get services
kubectl scale deployment hello-app --replicas=4 -n capstone
kubectl get deployments
docker tag hello-app:v2 hello-app:v3
minikube image load hello-app:v3
kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl rollout undo deployment/hello-app -n capstone

10.
nano pvc.yaml
kubectl apply -f pvc.yaml
kubectl get pv,pvc

11.
nano deploy.yml
ansible-playbook -i inventory deploy.yml
curl http://localhost:5002



