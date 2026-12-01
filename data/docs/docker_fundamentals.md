
# Docker Fundamentals

## 1. Images and Containers

A Docker image is an immutable template containing the application, its dependencies, and the instructions needed to run it.

A container is a runnable instance of an image. Multiple containers can be created from the same image, each with its own runtime configuration and writable layer.

Images are built in layers. When an image is rebuilt, Docker can reuse unchanged layers through its build cache.

## 2. Docker Architecture

Docker uses a client-server architecture.

- Docker client: sends commands such as `docker run` and `docker build`.
- Docker daemon (`dockerd`): builds, runs, and manages Docker objects.
- Docker API: enables communication between the client and daemon.

The client and daemon can run on the same machine or communicate remotely.

## 3. Container Lifecycle

Common commands:

- `docker run`: creates and starts a container.
- `docker ps`: lists running containers.
- `docker ps -a`: lists all containers, including stopped ones.
- `docker stop`: stops a running container.
- `docker start`: starts an existing stopped container.
- `docker rm`: removes a container.
- `docker logs`: displays container logs.
- `docker exec`: executes a command inside a running container.

Stopping a container does not remove it. Removing a container deletes its writable layer.

## 4. Port Publishing

Containers have their own network environment. Port publishing makes a container service accessible through a port on the host.

Example:

`docker run -d --name web -p 8080:80 nginx`

Here:
- `8080` is the host port.
- `80` is the container port.
- Traffic to host port 8080 is forwarded to port 80 inside the container.

Two containers cannot publish the same host port simultaneously.

## 5. Persistent Storage

Data written only to a container's writable layer is lost when that container is removed.

Docker volumes store data outside the lifecycle of individual containers.

Named volumes can be reused by multiple containers and remain available after a container is deleted.

Example:

`docker run -d --name database -v db-data:/var/lib/data example-image`

The `db-data` volume persists independently of the container.

## 6. Docker Compose

Docker Compose manages multi-container applications using a `compose.yaml` configuration file.

A Compose configuration can define:
- Services
- Networks
- Volumes
- Environment variables
- Port mappings

Common commands:

- `docker compose up -d`: starts the application services in the background.
- `docker compose ps`: lists Compose-managed containers.
- `docker compose logs`: displays service logs.
- `docker compose down`: stops and removes the containers and networks created by `up`.

Volumes are not removed by `docker compose down` unless the `--volumes` option is specified.

## Sources

- https://docs.docker.com/get-started/docker-overview/
- https://docs.docker.com/learn/content/what-is-a-container/
- https://docs.docker.com/learn/content/run-your-first-container/
- https://docs.docker.com/engine/storage/volumes
- https://docs.docker.com/get-started/introduction/index.html

Document type: Curated technical notes
Topic: Docker fundamentals
