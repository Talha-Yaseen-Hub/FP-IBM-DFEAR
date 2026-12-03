# Full Stack Developer Capstone — Cars Dealership

A full-stack web application for **Best Cars Dealership**, a national car retailer in the U.S., enabling customers to browse dealership branches across states, filter dealers, read customer reviews with automated sentiment analysis, and submit new vehicle reviews.

## Tech Stack
- **Frontend:** React, HTML5, CSS3, Bootstrap 5
- **Backend Web Server:** Python, Django, Django REST endpoints
- **Database Microservice:** Node.js, Express, MongoDB (Dealerships & Reviews)
- **Relational Database:** SQLite (Users, CarMake, CarModel)
- **Sentiment Analysis Microservice:** Python, Flask, NLTK VADER
- **DevOps & Deployment:** Docker, Kubernetes, IBM Cloud Code Engine, GitHub Actions CI/CD

## Key Features
- User authentication (Login, Registration, Logout, Django Admin)
- Static informational pages (`About Us`, `Contact Us`)
- Dynamic dealership directory with state-based filtering
- Dealer detail view with real-time sentiment badges (`positive`, `neutral`, `negative`)
- Authenticated review submission with car make, model, and purchase year
- Automated linting and CI/CD pipeline via GitHub Actions
