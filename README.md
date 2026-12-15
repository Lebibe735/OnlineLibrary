# Online Library System – Microservices with Docker

A containerized Online Library System developed using a microservices architecture. The project consists of three independent services, each responsible for a specific functionality and connected to its own dedicated database.

The application uses **Python, Flask, PostgreSQL, MongoDB, PHP, MySQL, Docker, and Docker Compose**.

## 1. Project Overview

The Online Library System is divided into three independent microservices:

- **Catalog Service:** Manages books and their information.
- **User Service:** Manages user profiles.
- **Order Service:** Manages book orders.

Each microservice has its own database running in a separate Docker container. The application services communicate with their respective databases through a shared Docker network.

The main objective of this project is to demonstrate microservices architecture, database independence, containerization, Docker networking, persistent storage, and REST API development using different technologies.

## 2. Architecture

The application consists of six Docker containers:

| Container | Technology | Responsibility |
|---|---|---|
| catalog-service | Python + Flask | Book management API |
| catalog-db | PostgreSQL | Stores book information |
| user-service | Python + Flask | User management API |
| user-db | MongoDB | Stores user profiles |
| order-service | PHP | Order management API |
| order-db | MySQL | Stores book orders |

Each application service communicates only with its corresponding database.

### Architecture Diagram

```text
                    ONLINE LIBRARY SYSTEM
                              |
                   Docker Network: library-net
                              |
             +----------------+----------------+
             |                |                |
             v                v                v
      CATALOG SERVICE   USER SERVICE    ORDER SERVICE
          Flask             Flask            PHP
        Port 5000         Port 5001        Port 5002
             |                |                |
             v                v                v
         PostgreSQL         MongoDB           MySQL
         catalog-db         user-db          order-db
             |                |                |
             v                v                v
       catalog-data        user-data        order-data
          Volume             Volume           Volume
```

### Database Independence

Each microservice has its own database instance:

- Catalog Service uses PostgreSQL.
- User Service uses MongoDB.
- Order Service uses MySQL.

Although all six containers are connected to the same Docker network, the application services do not share database instances or directly access each other's databases.

The Order Service stores user and book identifiers as references in its orders. The current implementation does not perform automatic cross-service validation of these references.

## 3. Technologies Used

### Backend Technologies

- **Python:** Programming language used for the Catalog and User services.
- **Flask:** Lightweight Python web framework used to develop REST APIs.
- **PHP:** Programming language used for the Order Service.

### Databases

- **PostgreSQL:** Relational database used by the Catalog Service.
- **MongoDB:** NoSQL document database used by the User Service.
- **MySQL:** Relational database used by the Order Service.

### Containerization and Infrastructure

- **Docker:** Used to containerize the application services and databases.
- **Docker Compose:** Used to build, configure, run, and manage all six containers.
- **Docker Network:** Provides communication between containers through the shared `library-net` network.
- **Docker Volumes:** Provide persistent storage for database data.

### API Testing

- **Postman:** Used to test HTTP endpoints and verify CRUD operations.

## 4. Project Structure

```text
onlinelibrary/
│
├── docker-compose.yml
├── README.md
├── .gitignore
│
├── catalog-service/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── user-service/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── order-service/
    ├── index.php
    └── Dockerfile
```

### Folder Descriptions

**catalog-service/**

Contains the Flask application responsible for book management.

- `app.py`: Implements book CRUD endpoints and PostgreSQL connectivity.
- `requirements.txt`: Contains Flask and psycopg2-binary dependencies.
- `Dockerfile`: Defines the image used to build the Catalog Service container.

**user-service/**

Contains the Flask application responsible for user management.

- `app.py`: Implements user CRUD endpoints and MongoDB connectivity.
- `requirements.txt`: Contains Flask and PyMongo dependencies.
- `Dockerfile`: Defines the image used to build the User Service container.

**order-service/**

Contains the PHP application responsible for managing orders.

- `index.php`: Implements order CRUD endpoints and MySQL connectivity using PDO.
- `Dockerfile`: Defines the PHP image and installs the required PDO MySQL extension.

**docker-compose.yml**

Defines all six containers, their configurations, environment variables, ports, shared network, and persistent volumes.

## 5. Prerequisites

Before running the project, make sure the following software is installed:

1. [Docker Desktop](https://www.docker.com/products/docker-desktop/)
2. [Git](https://git-scm.com/downloads)
3. [Postman](https://www.postman.com/downloads/) (for API testing)

Docker Desktop must be running before executing Docker commands.

No separate installation of Python, PHP, PostgreSQL, MongoDB, or MySQL is required on the host machine. These dependencies and databases are provided through Docker images and containers.

## 6. How to Run the Project

Follow these steps to run the complete application.

### Step 1: Clone the Repository

Open CMD, PowerShell, or a terminal and execute:

```bash
git clone https://github.com/Lebibe735/OnlineLibrary.git
```

Navigate into the project directory:

```bash
cd onlinelibrary
```

### Step 2: Start Docker Desktop

Make sure Docker Desktop is running.

Verify the Docker installation:

```bash
docker --version
docker compose version
```

### Step 3: Validate the Docker Compose Configuration

Before starting the application, execute:

```bash
docker compose config
```

This command checks the Docker Compose configuration and displays the resolved configuration if it is valid.

### Step 4: Build and Start All Containers

From the root directory containing `docker-compose.yml`, execute:

```bash
docker compose up --build -d
```

This command:

- Builds the Catalog Service image.
- Builds the User Service image.
- Builds the Order Service image.
- Downloads the required PostgreSQL, MongoDB, and MySQL images if they are not already available.
- Creates and starts all six containers.
- Creates the shared Docker network.
- Creates the named volumes for persistent database storage.
- Connects each application service to its corresponding database.

The `-d` option runs the containers in detached mode, meaning they continue running in the background.

### Step 5: Verify the Containers

Execute:

```bash
docker compose ps
```

All six containers should be running.

### Step 6: Access the Services

The three microservices are accessible through the following base URLs:

| Service | URL |
|---|---|
| Catalog Service | http://localhost:5000 |
| User Service | http://localhost:5001 |
| Order Service | http://localhost:5002 |

The API endpoints are described in Section 9.

### Step 7: Stop the Application

To stop the containers and remove the Compose network, execute:

```bash
docker compose down
```

The named database volumes are preserved.

To start the application again:

```bash
docker compose up -d
```

**Important:** Avoid using `docker compose down -v` if you want to preserve the database data. The `-v` option removes the associated named volumes.

## 7. Docker Configuration

The project uses Docker Compose to manage all six containers.

### Service Ports

| Component | Internal Port | Host Port |
|---|---:|---:|
| Catalog Service | 5000 | 5000 |
| User Service | 5001 | 5001 |
| Order Service | 5002 | 5002 |
| PostgreSQL | 5432 | Not exposed |
| MongoDB | 27017 | Not exposed |
| MySQL | 3306 | Not exposed |

The application ports allow access from the local machine. The database ports are not exposed to the host machine.

Containers communicate with each other using their Docker service names and internal ports.

For example, the Catalog Service connects to PostgreSQL using `catalog-db:5432`, not `localhost`.

### Docker Network

A common bridge network named `library-net` is defined in Docker Compose.

```yaml
networks:
  library-net:
    driver: bridge
```

All six containers are connected to this network.

This allows application containers to reach their databases using Docker DNS service names:

- `catalog-db`
- `user-db`
- `order-db`

### Persistent Volumes

Three named Docker volumes are configured:

| Volume | Database | Container Storage Path |
|---|---|---|
| catalog-data | PostgreSQL | `/var/lib/postgresql/data` |
| user-data | MongoDB | `/data/db` |
| order-data | MySQL | `/var/lib/mysql` |

The volumes are defined in Docker Compose:

```yaml
volumes:
  catalog-data:
  user-data:
  order-data:
```

They are mounted into their respective database containers.

This allows database data to persist independently of the lifecycle of the containers.

## 8. Database Configuration

Each microservice has its own database name, username, and password.

The database configuration is provided through environment variables in `docker-compose.yml`.

### Catalog Service – PostgreSQL

| Variable | Value |
|---|---|
| DB_HOST | catalog-db |
| DB_NAME | library_catalog |
| DB_USER | catalog_user |
| DB_PASS | catalog_pass |
| DB_PORT | 5432 |

The Catalog Service uses `psycopg2` to establish a connection to PostgreSQL.

The application creates a `books` table with the following fields:

| Field | Type | Description |
|---|---|---|
| id | SERIAL | Primary key |
| title | VARCHAR(150) | Book title |
| author | VARCHAR(100) | Book author |
| genre | VARCHAR(50) | Book genre |
| published_year | INTEGER | Year of publication |

### User Service – MongoDB

| Variable | Value |
|---|---|
| DB_HOST | user-db |
| DB_NAME | library_users |
| DB_USER | user_user |
| DB_PASS | user_pass |
| DB_PORT | 27017 |

The User Service uses PyMongo to communicate with MongoDB.

The application uses a `users` collection to store user documents.

A user document contains:

- `_id`: MongoDB-generated document identifier.
- `name`: User's name.
- `email`: User's email address.

The MongoDB application connects using the configured administrative authentication database (`admin`).

### Order Service – MySQL

| Variable | Value |
|---|---|
| DB_HOST | order-db |
| DB_NAME | library_orders |
| DB_USER | order_user |
| DB_PASS | order_pass |
| DB_PORT | 3306 |

The Order Service uses PHP PDO to connect to MySQL.

The application creates an `orders` table with the following fields:

| Field | Type | Description |
|---|---|---|
| id | INT | Primary key, auto-increment |
| user_id | INT | Reference to a user |
| book_id | INT | Reference to a book |
| quantity | INT | Number of books ordered |
| order_date | TIMESTAMP | Date and time of the order |

**Note:** The credentials documented above are development credentials used for this educational project. They should be replaced with securely managed credentials before production deployment.

## 9. API Endpoints

All services expose HTTP endpoints that accept and return JSON.

### 9.1 Catalog Service

Base URL:

```text
http://localhost:5000
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/catalog` | Retrieve all books |
| GET | `/catalog/{book_id}` | Retrieve a book by ID |
| POST | `/catalog` | Create a new book |
| PUT | `/catalog/{book_id}` | Update a book |
| DELETE | `/catalog/{book_id}` | Delete a book |

**Example: Create a Book**

```http
POST http://localhost:5000/catalog
```

Request body:

```json
{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "genre": "Classic",
    "published_year": 1925
}
```

Expected response: `201 Created`.

### 9.2 User Service

Base URL:

```text
http://localhost:5001
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/users` | Retrieve all users |
| GET | `/users/{user_id}` | Retrieve a user by ID |
| POST | `/users` | Create a new user |
| PUT | `/users/{user_id}` | Update a user |
| DELETE | `/users/{user_id}` | Delete a user |

**Example: Create a User**

```http
POST http://localhost:5001/users
```

Request body:

```json
{
    "name": "John Smith",
    "email": "john.smith@example.com"
}
```

Expected response: `201 Created`.

MongoDB generates an ObjectId for each user. The API returns this identifier as a string.

### 9.3 Order Service

Base URL:

```text
http://localhost:5002
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/orders` | Retrieve all orders |
| GET | `/orders/{order_id}` | Retrieve an order by ID |
| POST | `/orders` | Create a new order |
| PUT | `/orders/{order_id}` | Update an order |
| DELETE | `/orders/{order_id}` | Delete an order |

**Example: Create an Order**

```http
POST http://localhost:5002/orders
```

Request body:

```json
{
    "user_id": 1,
    "book_id": 1,
    "quantity": 2
}
```

Expected response: `201 Created`.

The `user_id` and `book_id` values are stored as references in the order. The current implementation does not automatically verify their existence in the other services.

## 10. Testing with Postman

Postman was used to test the three microservices independently.

The following CRUD operations were tested:

**Catalog Service**
- Retrieve all books.
- Create a book.
- Retrieve a book by ID.
- Update a book.
- Delete a book.

**User Service**
- Retrieve all users.
- Create a user.
- Retrieve a user by ID.
- Update a user.
- Delete a user.

**Order Service**
- Retrieve all orders.
- Create an order.
- Retrieve an order by ID.
- Update an order.
- Delete an order.

The following HTTP status codes were observed during testing:

| HTTP Status | Meaning |
|---|---|
| 200 OK | Request completed successfully |
| 201 Created | Resource successfully created |
| 400 Bad Request | Invalid request data |
| 404 Not Found | Requested resource does not exist |
| 405 Method Not Allowed | HTTP method is not supported for the requested endpoint |

Testing confirmed that each microservice can independently perform its database operations through its API.

## 11. Useful Docker Commands

The following commands are useful when managing and debugging the application.

**Validate Docker Compose configuration:**

```bash
docker compose config
```

**Build and start all services:**

```bash
docker compose up --build -d
```

**Start existing services:**

```bash
docker compose up -d
```

**List running containers:**

```bash
docker compose ps
```

**View logs from all services:**

```bash
docker compose logs
```

**View logs from a specific service:**

```bash
docker logs catalog-service
docker logs user-service
docker logs order-service
```

**List Docker networks:**

```bash
docker network ls
```

**Inspect the project network:**

```bash
docker network inspect onlinelibrary_library-net
```

**List Docker volumes:**

```bash
docker volume ls
```

**Stop and remove containers:**

```bash
docker compose down
```

## 12. Conclusion

This project demonstrates the implementation of a basic microservices-based Online Library System using different programming languages, frameworks, and database technologies.

By separating the Catalog, User, and Order functionalities into independent services, each service can manage its own data and database operations.

Docker and Docker Compose simplify deployment and management by running the entire application infrastructure in containers.

The project demonstrates:

- Microservices architecture and service separation.
- Independent database instances.
- REST API development and CRUD operations.
- Database connectivity through environment variables.
- Dockerfile creation and containerization.
- Docker Compose orchestration.
- Container networking.
- Persistent database volumes.
- API testing using Postman.
