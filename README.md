# Content Planner MVP

A simple full-stack MVP to create, store, and manage content ideas efficiently.



## 🚀 Track Chosen & Why

**Track: Full Stack Development**  
I chose this track to demonstrate my ability to design, build, and connect both frontend and backend systems while following clean architecture and API-driven development.



## ✅ Features Implemented

- [x] Create content ideas
- [x] View all content ideas
- [x] RESTful API using FastAPI
- [x] SQLite database integration
- [x] React-based frontend UI
- [x] API documentation with Swagger


## 🛠 Tech Stack

**Frontend**
- React
- Vite
- JavaScript
- CSS

**Backend**
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

**Tools**
- Git & GitHub
- OBS / Loom (demo video)



## ▶️ How to Run Locally

### 1️⃣ Clone Repository
```bash
git clone https://github.com/hysanjay/content-planner-mvp.git
cd content-planner-mvp

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

cd frontend
npm install
npm run dev

## API Endpoints
| Method | Endpoint | Description               |
| ------ | -------- | ------------------------- |
| GET    | `/ideas` | Fetch all content ideas   |
| POST   | `/ideas` | Create a new content idea |


## Data Model
| Field       | Type                  |
| ----------- | --------------------- |
| id          | Integer (Primary Key) |
| title       | String                |
| description | String                |
| created_at  | DateTime              |


## AI Usage Log

Used AI tools for:
Debugging errors
Understanding FastAPI patterns
Improving README clarity
All core logic, structure, and implementation decisions were done manually.

## Trade-offs & Next Improvements
No authentication (kept MVP simple)
SQLite used instead of PostgreSQL
Basic UI without advanced styling

## Future Improvements
User authentication
AI-powered content suggestions
Deployment on cloud (Render/Vercel)
Better UI/UX and filters
