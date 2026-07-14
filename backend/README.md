# Ahava Church Backend API

A FastAPI backend for the Ahava Church website with MongoDB database.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install and start MongoDB locally or update `.env` with your MongoDB connection string

3. Run the seed script to populate sample data:
```bash
python seed_data.py
```

4. Start the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Endpoints

### Events
- `GET /events` - Get all events
- `POST /events` - Create new event
- `GET /events/{event_id}` - Get specific event

### Projects
- `GET /projects` - Get all projects
- `POST /projects` - Create new project
- `GET /projects/{status}` - Get projects by status (ongoing, upcoming, completed)

### Ministries
- `GET /ministries` - Get all ministries
- `POST /ministries` - Create new ministry

### Contacts
- `POST /contacts` - Submit contact form
- `GET /contacts` - Get all contacts (admin)

### Testimonies
- `POST /testimonies` - Submit testimony
- `GET /testimonies` - Get approved testimonies

### Leadership
- `GET /leadership` - Get leadership team
- `POST /leadership` - Add new leader