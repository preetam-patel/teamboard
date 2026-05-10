# TeamBoard Backend API

## Project Overview
TeamBoard is an AI-powered Knowledge Base backend built using Django and Django REST Framework.  
It allows companies to register, receive an API key, query the knowledge base, and lets admin users view platform usage analytics.

---

## Features

- Company registration with JWT authentication
- Auto Company profile creation using Django signals
- Auto-generated API key
- Login endpoint
- Knowledge Base search endpoint
- Query logging for every search
- Admin-only usage summary dashboard
- Custom permission for admin access
- PostgreSQL / SQLite database support

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SimpleJWT
- PostgreSQL (or SQLite)
- Python Dotenv

---

## Setup Instructions

### 1. Clone repository

```bash
git clone <your-github-repo-url>
cd teamboard