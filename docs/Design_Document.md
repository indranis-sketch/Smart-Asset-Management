# Smart Asset Management and Resource Allocation Platform
## Design Document

---

### 1. Problem Understanding
**The Challenge:**
Organizations and university councils (like the Cultural Council of IIT Roorkee) frequently manage a large pool of shared resources (e.g., DSLR Cameras, Studio Lighting, Costumes). Currently, resource management relies heavily on fragmented communication channels, manual registers, and spreadsheets. This leads to operational inefficiencies, scheduling conflicts, resource underutilization, and delayed returns.

**The Objective:**
To design and develop a full-stack, centralized Asset Management and Resource Allocation Platform. The platform must provide a streamlined approach to inventory management, asset booking, approval workflows, and utilization tracking. Additionally, it aims to integrate AI/ML forecasting to predict asset demand based on historical usage data.

---

### 2. System Architecture
The platform is designed using a modern decoupled client-server architecture.

```mermaid
graph TD;
    Client[Frontend: Vanilla JS, HTML, CSS] -->|REST API via HTTP/JSON| Server[Backend: FastAPI Python];
    Server -->|SQL Queries| DB[(Database: SQLite)];
    Server -->|Loads Model & Predicts| ML[AI/ML Service: Random Forest];
    
    subgraph Containerized Deployment
    Server
    DB
    ML
    end
```

**Components:**
1. **Frontend Client:** A responsive Single Page Application (SPA) utilizing glassmorphism aesthetics. Communicates with the backend using RESTful APIs.
2. **Backend Server:** Built using FastAPI (Python). It serves the frontend static files, handles JWT authentication, performs business logic, and orchestrates database transactions.
3. **Database:** SQLite is used as a lightweight, persistent relational database mapped via SQLAlchemy ORM.
4. **ML Service:** A pre-trained `scikit-learn` Random Forest Regressor model loaded into the backend to predict daily asset demand.

---

### 3. Database Schema
The database uses a relational model with three primary entities: `Users`, `Assets`, and `Bookings`.

**Table: `users`**
- `id` (Primary Key, Integer)
- `email` (String, Unique)
- `hashed_password` (String)
- `role` (String) - Defines whether the user is an 'admin' or 'user'.

**Table: `assets`**
- `id` (Primary Key, Integer)
- `name` (String) - e.g., "DSLR Camera"
- `category` (String)
- `description` (Text)
- `quantity` (Integer) - Total available units.
- `status` (String) - "Available", "In Use", or "Maintenance".

**Table: `bookings`**
- `id` (Primary Key, Integer)
- `asset_id` (Foreign Key -> assets.id)
- `user_id` (Foreign Key -> users.id)
- `start_date` (DateTime)
- `end_date` (DateTime)
- `status` (String) - "Pending", "Approved", "Rejected", or "Returned".

---

### 4. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS ||--o{ BOOKINGS : "places"
    USERS {
        int id PK
        string email
        string hashed_password
        string role
    }
    
    ASSETS ||--o{ BOOKINGS : "is booked in"
    ASSETS {
        int id PK
        string name
        string category
        int quantity
        string status
    }
    
    BOOKINGS {
        int id PK
        int asset_id FK
        int user_id FK
        datetime start_date
        datetime end_date
        string status
    }
```

---

### 5. API Overview
The backend exposes a RESTful API. All endpoints (except login/registration) are protected by JWT Bearer Authentication.

**Authentication:**
- `POST /api/users/` - Register a new user.
- `POST /api/token` - Authenticate user and return a JWT token.

**Assets (Inventory):**
- `GET /api/assets/` - Retrieve all assets and their current availability.
- `POST /api/assets/` - Create a new asset (Admin only).

**Bookings (Workflows):**
- `POST /api/bookings/` - Place a new booking request for an asset.
- `GET /api/bookings/` - View bookings (Admins see all, Users see their own).
- `PUT /api/bookings/{id}/status` - Update booking status to Approved/Rejected/Returned (Admin only).

**AI/ML Analytics:**
- `GET /api/analytics/forecast` - Returns the predicted booking demand for each asset for the current day (Admin only).

---

### 6. Design Decisions
1. **Vanilla JS over Heavy Frameworks:** To reduce complexity and dependency bloat (eliminating the need for `npm` node modules), the frontend relies on highly optimized Vanilla JS. This ensures rapid load times while still delivering a reactive user experience.
2. **Glassmorphism UI:** Chose a modern UI approach using frosted glass panels and CSS variables. This creates a high-end, engaging user experience that encourages adoption.
3. **FastAPI for Backend:** Selected for its exceptional performance, out-of-the-box async support, and native data validation using Pydantic schemas. 
4. **Machine Learning Integration:** Rather than just a standard CRUD app, we incorporated an AI/ML demand forecasting model. The model is trained offline on synthetic historical data and loaded into FastAPI using `joblib` for low-latency live predictions.
5. **Containerization (Docker):** The application relies on a single `Dockerfile` and `docker-compose.yml`. This completely eliminates the "it works on my machine" problem, allowing for immediate deployment.
