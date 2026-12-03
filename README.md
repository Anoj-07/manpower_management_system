## Overview

The **Manpower Management System** is a web-based recruitment and personnel management application designed to organize manpower recruitment operations.

The platform provides a centralized system for managing companies, countries, recruitment opportunities, candidate information, employee records, and website content.

It includes a RESTful API backend, a customized Django administration portal, and content management capabilities.

The application follows a modular Django architecture, separating data models, serializers, API views, selectors, services, and administrative configurations.

![Company Management](Screenshot%20from%202026-12-03%2011-46-15.png)
## Features

### 1. Authentication & User Management

- Custom user model based on Django `AbstractUser`.
- Django authentication integration.
- Centralized user management.

### 2. Company & Country Management

- Register and manage companies.
- Maintain destination country records.
- Organize company information for recruitment operations.

### 3. Recruitment Management

- Create and manage recruitment job opportunities.
- Maintain salary and vacancy information.
- Associate jobs with registered companies.
- Track recruitment statistics and vacancy totals.

### 4. Client & Candidate Records

- Manage recruitment-related client records.
- Store passport and citizenship information.
- Track destination countries and departure information.
- Maintain recruitment-related administrative remarks.

### 5. Employee Management

- Maintain employee profiles.
- Store contact and employment information.
- Manage profile images, addresses, and salary records.
- Track employee citizenship information.

### 6. Website Content Management

- Manage homepage content.
- Update About and Services sections.
- Manage blog content.
- Maintain Contact page information.

### 7. Administration Portal

- Customized Django Unfold administration interface.
- Tailwind CSS and DaisyUI styling.
- Custom model administration.
- Centralized management of application records.

### 8. REST API Infrastructure

- Reusable API response structure.
- Pagination and metadata.
- Search and sorting functionality.
- Record totals and recruitment statistics.
- Modular serializers, views, selectors, and services.

### 9. Performance Testing

- Locust-based API load testing.
- Company creation endpoint performance evaluation.

---

## Technology Stack

| Category             | Technologies          |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Backend Framework    | Django                |
| API Framework        | Django REST Framework |
| Databases            | PostgreSQL    |
| Administration       | Django Unfold         |
| UI Styling           | Tailwind CSS, DaisyUI |
| Authentication       | Django AbstractUser   |
| Image Processing     | Pillow                |
| Configuration        | Python Decouple       |
| API Integration      | Django CORS Headers   |
| Testing              | Django Test Framework |
| Load Testing         | Locust                |
| Version Control      | Git, GitHub           |

---

## Application Modules

| Module             | Description                                           |
| ------------------ | ----------------------------------------------------- |
| Authentication     | User authentication and management                    |
| Companies          | Company registration and management                   |
| Countries          | Destination country management                        |
| Recruitment        | Job vacancies, salary and recruitment statistics      |
| Client Records     | Passport, citizenship and deployment information      |
| Employees          | Employee profiles and employment records              |
| Website CMS        | Home, About, Services, Blog and Contact content       |
| Administration     | Customized Django Unfold dashboard                    |
| API Infrastructure | Serializers, pagination, search and response handling |

---

## API Endpoints

The application provides RESTful endpoints for managing recruitment and website data.

| Endpoint                             | Purpose                    |
| ------------------------------------ | -------------------------- |
| `/v1/api/apps/books/companies/`      | Company management         |
| `/v1/api/apps/books/countries/`      | Country management         |
| `/v1/api/apps/records/company-jobs/` | Recruitment job management |
| `/v1/api/websites/about/`            | Website About content      |
| `/management-portal/staff-records/`  | Staff record management    |

**Note:** These are representative endpoints. Refer to the source code for the complete API implementation and supported HTTP methods.

---

## Architecture

The application uses a modular, layered Django architecture.

```text
                  Client / Admin Interface
                            |
                            v
                    Django Application
                            |
                  +---------+---------+
                  |                   |
                  v                   v
               API Layer         Admin Portal
                  |                   |
                  v                   v
             API Views          Django Unfold
                  |
                  v
              Serializers
                  |
                  v
           Selectors / Services
                  |
                  v
              Django Models
                  |
                  v
             Database Layer
                  |
             +----+----+
             |         |
         PostgreSQL  SQLite
```

The architecture separates API handling, serialization, business operations, database models, and administrative functionality.

---

## Installation

### Prerequisites

- Python 3.x
- pip
- Git
- PostgreSQL (for PostgreSQL configuration)

### 1. Clone the repository

```bash
git clone https://github.com/Anoj-07/manpower_management_system.git

cd manpower_management_system
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Configure the environment variables required by the project using your local `.env` file.

Set the appropriate database connection, Django secret key, and other application settings.

Never commit production credentials or secret keys to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

**Installation note:** These are standard Django setup commands. Confirm the actual settings module, dependency file, environment variable names, and database configuration in the repository before using them.

---

## Testing & Performance

### Django Tests

```bash
python manage.py test
```

### Locust Load Testing

The project includes Locust scripts for evaluating the company creation API endpoint.

Start Locust:

```bash
locust -f locustfile.py
```

Open the Locust interface:

```text
http://localhost:8089
```

Configure the number of simulated users and spawn rate, then run the test against the target API.

---

## Project Screenshots

Add actual screenshots of the running application here.

| Administration Dashboard | Company Management     |
| ------------------------ | ---------------------- |
| `assets/dashboard.png`   | `assets/companies.png` |

| Recruitment Management   | Employee Management    |
| ------------------------ | ---------------------- |
| `assets/recruitment.png` | `assets/employees.png` |

---

## Engineering Highlights

- Developed reusable Django models with UUID-based references and audit fields.
- Implemented record creation and modification tracking.
- Added soft-deletion functionality and administrative remarks.
- Built reusable API pagination, search, and sorting mechanisms.
- Implemented recruitment statistics and vacancy calculations.
- Separated API views, serializers, selectors, and services.
- Configured environment-based database settings.
- Developed Locust scripts for API performance testing.

---

## Future Improvements

- Role-based access control and granular permissions.
- Automated recruitment workflow management.
- Advanced reporting and analytics.
- API documentation using OpenAPI / Swagger.
- Docker-based deployment.
- Automated testing and CI/CD integration.

---

## Author

**Anoj Rawal**

Junior Python Backend Developer

- GitHub: [@Anoj-07](https://github.com/Anoj-07)
- Project Repository: [manpower_management_system](https://github.com/Anoj-07/manpower_management_system)

---

\<p align="center">
&#x20; Built with Python, Django and Django REST Framework.
\</p>
