# Poump - Personal AI-Driven Social Media Automation

Poump is a private, intelligent automation platform for managing Threads, Instagram, and Facebook accounts. It's designed for personal use, providing AI-powered content generation, scheduling, and engagement analysis.

## Features

- **AI Content Generation**: Uses Gemini Nano (with OpenRouter fallback) to create captions and images.
- **Intelligent Agent**: Automates content scheduling, posting, and engagement based on performance data.
- **Re-Human Interaction System**: Generates authentic, human-like replies to comments and messages.
- **Deep Analytics**: Tracks post performance, audience engagement, and follower trends.
- **Rate Limit Enforcement**: Strictly adheres to Meta API rate limits (200 requests/hour for Facebook).
- **Keep-Alive Mechanism**: Prevents the Render instance from sleeping with periodic pings.
- **Modern Tech Stack**: FastAPI/Python backend, Next.js/React frontend, and PostgreSQL database.
- **Deployable on Render**: Includes `build.sh` and `Dockerfile` for easy deployment.

## Project Structure

```
poump/
├── backend/
│   ├── app/
│   │   ├── api/v1/
│   │   ├── core/
│   │   ├── crud/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── alembic/
│   └── main.py
├── frontend/
│   ├── app/
│   ├── components/
│   ├── hooks/
│   ├── lib/
│   └── public/
├── .env.example
├── build.sh
├── Dockerfile
└── README.md
```

## Setup and Deployment

### 1. Environment Variables

Copy `.env.example` to `.env` and fill in your credentials. These can also be set directly in your hosting provider's environment settings (e.g., Render).

### 2. Local Development

**Backend:**
```bash
cd backend
pip install -r requirements.txt
# Set up a local PostgreSQL database and update DATABASE_URL
alembic upgrade head
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

### 3. Deployment on Render

1.  Create a new "Web Service" on Render and connect your Git repository.
2.  Set the **Build Command** to `./build.sh`.
3.  Set the **Start Command** to `uvicorn backend.main:app --host 0.0.0.0 --port 10000`.
4.  Add your environment variables in the Render dashboard.
5.  Deploy!

### Docker Deployment

The project includes a multi-stage `Dockerfile` that builds the frontend and backend into a single container.

**Build the Docker image:**
```bash
docker build -t poump .
```

**Run the Docker container:**
```bash
docker run -p 10000:10000 --env-file .env poump
```
The application will be accessible at `http://localhost:10000`.

## Re-Human Interaction System

This system generates personalized, context-aware replies to comments and mentions, mimicking a natural conversational style. It is configured via environment variables:
- `REHUMAN_REPLY_FREQUENCY`: Controls how often the agent replies.
- `REHUMAN_PERSONALIZATION_LEVEL`: Adjusts the depth of personalization in replies.

## Keep-Alive Ping

A background task automatically sends an HTTP GET request to `KEEP_ALIVE_ENDPOINT` every `KEEP_ALIVE_PING_INTERVAL` minutes to keep the Render service active. This is hardcoded into the application's core loop.

## Facebook Rate Limit Management

The system includes a middleware that tracks all outgoing requests to the Facebook API, ensuring the total count remains under the `FACEBOOK_RATE_LIMIT_HOURLY` (default: 200) limit. If the limit is approached, the system will queue or delay non-essential requests.