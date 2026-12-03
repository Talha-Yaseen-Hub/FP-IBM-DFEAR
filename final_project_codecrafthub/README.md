# CodeCraftHub: Personalized Learning Platform

A full-stack personalized learning management platform for managing course listings with full CRUD functionality.

## Tech Stack
- **Backend:** Node.js, Express (`app.js`), JSON file storage (`courses.json`)
- **Frontend:** Single-page HTML/CSS/JavaScript dashboard (`index.html`)

## API Endpoints
- `GET /api/courses` — List all courses
- `GET /api/courses/:id` — Get a single course by ID
- `POST /api/courses` — Create a new course (`name`, `description`, `target_date`, `status`)
- `PUT /api/courses/:id` — Update an existing course
- `DELETE /api/courses/:id` — Delete a course

## Running Locally
```bash
npm install
npm start
```
Then open `http://localhost:5000` in your browser.
