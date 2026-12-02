# LetsTrack – Team Project & Issue Management API

LetsTrack is a backend REST API built with Python and Django REST Framework. It helps teams manage projects, add developers, assign tasks and track development progress.

I built this project to practise backend development, REST APIs, authentication, database relationships and Docker.

## Features

- **User authentication:** Register, log in using token authentication and view your profile.
- **Role-based access:** Separate access for managers and developers.
- **Project management:** Create, view, update and delete projects.
- **Team management:** Add developers to projects and view project members.
- **Task management:** Create, assign, update and delete tasks.
- **Task validation:** Only developers who are members of a project can be assigned its tasks.
- **Task tracking:** Manage task status (pending, in progress, completed) and priority (low, medium, high).
- **Developer access:** Developers can view their assigned tasks and update their status.
- **Search and filtering:** Search tasks by title or description and filter by status, priority or project.
- **Pagination and sorting:** Organise task results using pagination and ordering.
- **Automated tests:** Test API behaviour and permissions using Django REST Framework's `APITestCase`.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Django Filter
- Token Authentication
- Docker and Docker Compose
- Git and GitHub

## Project Structure

```text
LetsTrack/
├── accounts/          # User registration and authentication
├── projects/          # Projects and team memberships
├── tasks/             # Task management
├── config/            # Django project settings and URLs
├── .github/           # GitHub Actions workflows (in progress)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
└── README.md
```

## API Endpoints

### Accounts

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/accounts/register/` | Register a new user |
| POST | `/api/accounts/login/` | Log in and get an authentication token |
| GET | `/api/accounts/profile/` | View the logged-in user's profile |

### Projects

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/projects/` | List the manager's projects |
| POST | `/api/projects/` | Create a project |
| GET | `/api/projects/<id>/` | View a project |
| PATCH | `/api/projects/<id>/` | Update a project |
| DELETE | `/api/projects/<id>/` | Delete a project |
| POST | `/api/projects/members/` | Add a developer to a project |
| GET | `/api/projects/<id>/members/` | View project members |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | List tasks in the manager's projects |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/<id>/` | View a task |
| PATCH | `/api/tasks/<id>/` | Update a task |
| DELETE | `/api/tasks/<id>/` | Delete a task |
| GET | `/api/tasks/my-tasks/` | View the developer's assigned tasks |
| PATCH | `/api/tasks/<id>/update-status/` | Update an assigned task's status |

## Search, Filtering and Pagination

Some examples of task queries:

```text
/api/tasks/?status=pending
/api/tasks/?priority=high
/api/tasks/?search=authentication
/api/tasks/?ordering=-created_at
/api/tasks/?page=2
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/vaishagr29/LetsTrack.git
cd LetsTrack
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a PostgreSQL database and add your database credentials and Django secret key to a local `.env` file.

Use the environment variable names expected by `config/settings.py`.

Do not upload `.env` or database credentials to GitHub.

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## Running with Docker

Make sure Docker Desktop or Colima is running.

Build and start the containers:

```bash
docker-compose up --build
```

This starts the Django application and PostgreSQL database using Docker Compose.

To stop the containers:

```bash
docker-compose down
```

The PostgreSQL data is stored in a Docker volume, so stopping the containers does not normally delete the database.

## Running Tests

Run the task API tests:

```bash
python manage.py test tasks
```

The tests cover task access permissions, assignment validation and developer status updates.

## What I Learned

While building LetsTrack, I got practical experience with:

- Building REST APIs using Django REST Framework.
- Working with PostgreSQL and Django ORM relationships.
- Implementing token authentication and role-based permissions.
- Validating API requests using serializers.
- Testing API endpoints and permissions.
- Containerising a Django application with Docker and Docker Compose.
- Managing source code using Git and GitHub.

## Future Improvements

- Automate testing with GitHub Actions.
- Deploy the API to a cloud platform.
- Add API documentation using Swagger/OpenAPI.
- Expand automated test coverage.