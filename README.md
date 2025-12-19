# Content Planner MVP

A simple **Content Planning Web App** built with **React (Frontend)** and **FastAPI (Backend)**.  
This MVP allows users to **create, view, and manage content ideas**.



# Features

- Add new content ideas with a title.  
- View a list of all content ideas.  
- Status tracking for each idea (default: Draft).  
- Fully connected **frontend** and **backend** using **Axios** for API calls.  



# Tech Stack

**Frontend:** 
- React.js  
- Vite  
- Axios  

**Backend:**  
- FastAPI  
- SQLite (as database)  
- SQLAlchemy (ORM)  
- Uvicorn (ASGI server)  

**Others:**  
- Python 3.13  
- Node.js  
## Project Structure
content-planner-mvp/
├─ backend/ # FastAPI backend
│ ├─ main.py
│ ├─ models.py
│ ├─ schemas.py
│ ├─ database.py
│ └─ venv/ # Python virtual environment
├─ frontend/ # React frontend
│ ├─ src/
│ │ ├─ pages/IdeaPage.jsx
│ │ ├─ services/api.js
│ │ ├─ App.jsx
│ │ └─ main.jsx
│ └─ package.json
└─ README.md

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate    # Windows
pip install -r requirements.txt
uvicorn main:app --reload

Backend will run at: http://127.0.0.1:8000

cd frontend
npm install
npm run dev

Frontend will run at: http://localhost:5173

Usage

Open the frontend in your browser.
Add a content idea in the input field.
See all content ideas listed below.
Check browser console (F12) to confirm API responses.


Future Improvements

Add edit and delete functionality for ideas.
Add user authentication.
Deploy the app online with Docker or Vercel/Heroku.

Author
Sanjay B
GitHub: https://github.com/hysanjay
Email: tommsanjay@zohomail.in

