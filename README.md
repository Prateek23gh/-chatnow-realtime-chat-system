# Real-Time Chat System

## Overview

A production-style real-time chat application built using:

* React + Vite frontend
* FastAPI backend
* WebSockets for realtime communication
* MongoDB Atlas for persistence
* Redis (Upstash) for pub/sub and presence management
* JWT authentication
* Docker + Docker Compose
* Nginx reverse proxy
* Render + Vercel deployment

The system supports:

* Real-time room-based messaging
* JWT-based authentication
* Online user presence
* Typing indicators
* Browser notifications
* Persistent message storage
* Multi-room chat architecture
* Cloud deployment

---

# Architecture

```text
Frontend (React + Vite)
        ↓
     Nginx
        ↓
Backend (FastAPI + WebSockets)
        ↓
 ┌───────────────┬───────────────┐
 │               │               │
Redis Pub/Sub   MongoDB Atlas   JWT Auth
```

---

# Tech Stack

## Frontend

* React
* Vite
* Axios
* Tailwind CSS
* WebSocket API

## Backend

* FastAPI
* Uvicorn
* Motor (Async MongoDB Driver)
* Redis Asyncio
* JWT Authentication
* Pydantic

## Infrastructure

* Docker
* Docker Compose
* Nginx
* MongoDB Atlas
* Upstash Redis
* Render
* Vercel

---

# Features

## Authentication

* JWT-based login
* Token persistence using localStorage
* Secure websocket authentication

## Real-Time Messaging

* WebSocket-powered communication
* Multi-room architecture
* Realtime broadcast messaging
* Distributed pub/sub via Redis

## Presence System

* Online user tracking
* Presence polling
* Distributed presence management

## Typing Indicators

* Live typing updates
* Automatic timeout clearing

## Notifications

* Browser push notifications
* Room-aware notifications

## Persistence

* MongoDB Atlas storage
* Persistent message history
* Historical message loading

---

# Project Structure

```text
chat-system/
│
├── backend/
│   ├── app/
│   │   ├── db/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── websocket/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── Dockerfile
│   ├── package.json
│   └── .env
│
├── nginx/
│   └── default.conf
│
├── docker-compose.yml
│
└── README.md
```

---

# Local Development Setup

## Clone Repository

```bash
git clone <your-repository-url>
```

```bash
cd chat-system
```

---

# Backend Setup

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Frontend Setup

```bash
cd frontend
```

```bash
npm install
```

---

# Environment Variables

## Backend `.env`

```env
MONGO_URL=your_mongodb_atlas_url

REDIS_URL=your_upstash_redis_url

SECRET_KEY=your_secret_key

ALGORITHM=HS256

DATABASE_NAME=chatdb

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## Frontend `.env`

### Local

```env
VITE_API_URL=http://localhost/api
```

### Production

```env
VITE_API_URL=https://your-backend.onrender.com
```

---

# Running Locally Using Docker

## Start Containers

```bash
docker-compose up --build
```

---

## Access Application

Frontend:

```text
http://localhost
```

Backend Docs:

```text
http://localhost/docs
```

---

# API Documentation

## Authentication

### Signup

```http
POST /auth/signup
```

### Login

```http
POST /auth/login
```

Returns JWT access token.

---

## Messages

### Get Room Messages

```http
GET /messages/{room_id}
```

Query Params:

* limit
* skip

---

## Presence

### Online Users

```http
GET /presence/online-users
```

---

# WebSocket Events

## Connect

```text
/ws/{room_id}?token=JWT_TOKEN
```

---

# Chat Event

## Send

```json
{
  "type": "chat",
  "message": "Hello"
}
```

## Receive

```json
{
  "type": "chat",
  "sender": "user@example.com",
  "message": "Hello",
  "room_id": "general"
}
```

---

# Typing Event

## Send

```json
{
  "type": "typing"
}
```

## Receive

```json
{
  "type": "typing",
  "sender": "user@example.com"
}
```

---

# Docker Setup

## Services

* frontend
* backend
* nginx
* mongodb
* redis

---

# Nginx Reverse Proxy

The system uses Nginx for:

* frontend serving
* API proxying
* WebSocket proxying
* single public entrypoint

---

# Deployment

## Frontend Deployment

Platform:

* Vercel

### Steps

1. Connect GitHub repository
2. Set root directory to `frontend`
3. Add environment variables
4. Deploy

---

## Backend Deployment

Platform:

* Render

### Steps

1. Create Web Service
2. Connect GitHub repository
3. Set root directory to `backend`
4. Add environment variables
5. Deploy

---

# Production URLs

## Frontend

```text
https://chatnow-realtime-chat-system.vercel.app/
```

## Backend

```text
https://chatnow-8hcf.onrender.com/
```

---

# Security

## Implemented

* JWT Authentication
* Secure WebSocket token validation
* Environment variable isolation
* CORS middleware
* Protected WebSocket connections

---

# Scalability Considerations

The architecture is horizontally scalable because:

* Redis pub/sub enables distributed websocket broadcasting
* MongoDB Atlas is cloud-managed
* Stateless JWT authentication
* Nginx reverse proxying
* Containerized infrastructure

---

# Future Improvements

## Planned Enhancements

* Media uploads
* Direct messaging
* Read receipts
* Message reactions
* End-to-end encryption
* Redis caching layer
* Kubernetes deployment
* CI/CD pipelines
* Rate limiting
* Voice/video chat
* Message search
* Infinite scrolling

---

# Engineering Concepts Demonstrated

This project demonstrates:

* Full-stack engineering
* Realtime systems
* WebSocket architecture
* Distributed systems
* Redis pub/sub
* JWT authentication
* Cloud infrastructure
* Docker containerization
* Reverse proxying
* Production deployment
* API design
* State management
* Frontend/backend integration

---

# Troubleshooting

## Duplicate Messages

Cause:

* Multiple websocket connections

Fix:

* Use `useRef` for websocket instance

---

## 502 Bad Gateway

Cause:

* Backend unavailable
* Nginx proxy misconfiguration

Fix:

* Verify backend container status
* Check Nginx config

---

## CORS Errors

Fix:

Add production frontend domain to:

```python
CORSMiddleware
```

---

## WebSocket Failure In Production

Fix:

Use:

```text
wss://
```

instead of:

```text
ws://
```

---

# Resume Highlights

## Key Highlights

* Built a production-style realtime chat platform using FastAPI, React, Redis, MongoDB, Docker, and WebSockets.
* Implemented distributed realtime messaging architecture using Redis Pub/Sub.
* Deployed full-stack application using Render, Vercel, MongoDB Atlas, and Upstash Redis.
* Configured Nginx reverse proxying and secure websocket communication.

---

# License

MIT License
