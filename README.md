# AI System

![AI System Logo](images/ai.png)

## Overview

This is a distributed AI system that demonstrates microservices architecture with load balancing, scaling, and performance monitoring capabilities.

## Architecture

The system consists of three main services:

### 1. Frontend Service
- **Port**: 8000 (exposed to host)
- **Role**: API gateway that routes requests randomly to AI service or database
- **Features**:
  - 50% chance to call AI service `/process` endpoint
  - 50% chance to query database for request count
  - Returns JSON responses with service metadata

### 2. AI Service (Simulated)
- **Port**: 8001 (internal only)
- **Role**: Simulates AI processing with configurable load characteristics
- **Features**:
  - Random processing delays (0.1-1.0 seconds)
  - Load tracking with thread-safe counters
  - Intentional slowdown when concurrent requests > LOAD_THRESHOLD (default: 5)
  - Returns processing metrics in responses

### 3. Database Service
- **Port**: 5432 (PostgreSQL)
- **Role**: Simple data storage for request tracking
- **Features**:
  - PostgreSQL database with requests table
  - Basic count operations for demonstration

## Prerequisites

- Docker
- Docker Compose
- (Optional) Go (for `hey` load testing tool)

## Quick Start

### 1. Clone and Build
```bash
git clone <repository-url>
cd ai-system
docker-compose up --build
```

### 2. Test the System
```bash
curl http://localhost:8000
```

### 3. Generate Load (in a new terminal)
```bash
# 100 concurrent requests
seq 1 100 | xargs -n1 -P100 curl -s "http://localhost:8000" > /dev/null
```

## Scaling Demonstration

### Manual Scaling
```bash
# Scale AI service to 3 instances
docker-compose up -d --scale ai-service=3

# Verify scaling
docker-compose ps
```

### Load Testing
```bash
# Using curl (100 concurrent requests)
seq 1 100 | xargs -n1 -P100 curl -s "http://localhost:8000" > /dev/null

# Using hey (more precise)
hey -n 100 -c 100 http://localhost:8000
```

### Observing Scaling Effects
```bash
# Watch service status
watch -n 0.5 'docker-compose ps | grep ai-service'

# Monitor logs
docker-compose logs -f ai-service
```

## Environment Variables

### Frontend Service
- `AI_SERVICE_URL`: Internal AI service endpoint (default: `http://ai-service:8001`)
- `DB_URL`: Database connection string

### AI Service
- `LOAD_THRESHOLD`: Concurrent request threshold for slowdown simulation (default: 5)

## Key Features Demonstrated

- **Service Discovery**: Frontend automatically discovers AI service instances
- **Load Distribution**: Requests are round-robin distributed across scaled instances
- **Scaling Triggers**: AI service simulates performance degradation under load
- **Internal Networking**: Services communicate via Docker's internal network
- **Basic Metrics**: Each response includes performance and load data

## Sample Responses

### AI Service Response
```json
{
  "service": "ai-service",
  "processing_time": 0.42,
  "current_load": 6,
  "message": "Processed AI request"
}
```

### Database Response
```json
{
  "service": "frontend",
  "db_count": 42,
  "message": "Called database"
}
```

## Monitoring

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs ai-service
docker-compose logs frontend
```

### Container Status
```bash
docker-compose ps
docker stats
```

## Troubleshooting

### Common Issues
- **Port conflicts**: Ensure ports 8000 and 5432 are available
- **Build issues**: Run `docker-compose build --no-cache` to force rebuild
- **Database initialization**: Check `db/init.sql` for proper SQL syntax

### Reset System
```bash
# Stop and remove containers
docker-compose down

# Remove volumes (including database data)
docker-compose down -v

# Fresh start
docker-compose up --build
```

## Development

### Modifying Services
- **Frontend**: Edit `frontend/app.py`
- **AI Service**: Edit `ai-service/app.py`
- **Database**: Edit `db/init.sql`

### Adding New Features
1. Update the appropriate service code
2. Rebuild: `docker-compose up --build`
3. Test with: `curl http://localhost:8000`

## Project Structure

```
ai-system/
├── ai-service/     # AI processing backend
├── db/            # Database initialization
├── frontend/      # Web interface
└── docker-compose.yaml
```