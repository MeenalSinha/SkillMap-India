# System Architecture - SkillMap India

This document describes the technical architecture of the SkillMap India platform.

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     User Layer                          │
│  Web Browser (Desktop/Mobile) | Progressive Web App     │
└────────────────────┬────────────────────────────────────┘
                     │ HTTPS
┌────────────────────▼────────────────────────────────────┐
│                  Frontend Layer                          │
│  ┌──────────────────────────────────────────────────┐   │
│  │  React 18 + Vite + Tailwind CSS                  │   │
│  │  - Onboarding  - Dashboard  - Recommendations    │   │
│  │  - Regional Demand  - Chat Interface             │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────┘
                     │ REST API (JSON)
┌────────────────────▼────────────────────────────────────┐
│                  Backend Layer (API)                     │
│  ┌──────────────────────────────────────────────────┐   │
│  │  FastAPI + Uvicorn                               │   │
│  │  ┌────────────┐  ┌─────────────┐  ┌──────────┐ │   │
│  │  │ User API   │  │ Skills API  │  │ Chat API │ │   │
│  │  └────────────┘  └─────────────┘  └──────────┘ │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────────┬───────────────┬────────────────────┘
                     │               │
        ┌────────────▼─────┐  ┌──────▼──────────┐
        │  Business Logic  │  │  External APIs  │
        │  ┌────────────┐  │  │  ┌───────────┐ │
        │  │ AI Engine  │  │  │  │  OpenAI   │ │
        │  │ - Recommend│  │  │  │  GPT-3.5  │ │
        │  │ - Analyze  │  │  │  └───────────┘ │
        │  └────────────┘  │  └─────────────────┘
        └────────┬─────────┘
                 │ SQLAlchemy ORM
        ┌────────▼─────────┐
        │  Data Layer      │
        │  ┌────────────┐  │
        │  │ PostgreSQL │  │
        │  │  9 Tables  │  │
        │  └────────────┘  │
        └──────────────────┘
```

---

## Technology Stack

### Frontend
- **Framework:** React 18.2.0
- **Build Tool:** Vite 5.0.0
- **Styling:** Tailwind CSS 3.3.6
- **Routing:** React Router v6.20.0
- **HTTP Client:** Axios 1.6.2
- **Charts:** Recharts 2.10.3
- **Icons:** Lucide React 0.294.0

### Backend
- **Framework:** FastAPI 0.104.1
- **Server:** Uvicorn 0.24.0
- **ORM:** SQLAlchemy 2.0.23
- **Database Driver:** psycopg2-binary 2.9.9
- **Validation:** Pydantic 2.5.0
- **AI/ML:** Pandas 2.1.3, NumPy 1.26.2, Scikit-learn 1.3.2
- **LLM:** OpenAI API 1.3.5

### Database
- **DBMS:** PostgreSQL 14+
- **Tables:** 9 (normalized schema)
- **Relationships:** Foreign keys with cascading

### Deployment
- **Frontend:** Vercel / Netlify
- **Backend:** Render / Railway
- **Database:** Supabase / Neon (PostgreSQL)

---

## Database Schema

```sql
┌─────────────────┐
│     users       │
├─────────────────┤
│ id (PK)         │
│ name            │
│ email (UNIQUE)  │
│ state           │
│ district        │
│ education_level │
│ current_skills  │
└────────┬────────┘
         │ 1:N
         ├─────────────────┐
         │                 │
┌────────▼────────┐  ┌─────▼──────────────┐
│ recommendations │  │ skill_assessments  │
├─────────────────┤  ├────────────────────┤
│ id (PK)         │  │ id (PK)            │
│ user_id (FK)    │  │ user_id (FK)       │
│ skill_id (FK)   │  │ assessment_data    │
│ demand_score    │  │ skill_gaps         │
│ learning_path   │  └────────────────────┘
│ explanation     │
└─────────────────┘

┌─────────────────┐       ┌──────────────────┐
│     skills      │       │       jobs       │
├─────────────────┤       ├──────────────────┤
│ id (PK)         │       │ id (PK)          │
│ name (UNIQUE)   │       │ title            │
│ category        │       │ sector           │
│ difficulty      │       │ avg_salary_min   │
│ duration_days   │       │ avg_salary_max   │
└────────┬────────┘       └─────────┬────────┘
         │ 1:N                       │ 1:N
         │        N:M                │
         └──────┬─┴──────────────┬───┘
                │                │
         ┌──────▼────────────────▼─────┐
         │   job_skill_mappings        │
         ├─────────────────────────────┤
         │ id (PK)                     │
         │ job_id (FK)                 │
         │ skill_id (FK)               │
         │ importance                  │
         └─────────────────────────────┘

┌──────────────────┐       ┌────────────────────┐
│     regions      │       │ regional_job_demand│
├──────────────────┤       ├────────────────────┤
│ id (PK)          │       │ id (PK)            │
│ state            │◄──────│ region_id (FK)     │
│ district         │  1:N  │ job_id (FK)        │
│ population       │       │ demand_score       │
└──────────────────┘       │ openings_count     │
                           │ growth_trend       │
                           └────────────────────┘

┌──────────────────────┐
│ learning_resources   │
├──────────────────────┤
│ id (PK)              │
│ skill_id (FK)        │
│ title                │
│ url                  │
│ platform             │
│ duration_hours       │
│ cost                 │
└──────────────────────┘
```

---

## Component Architecture

### Frontend Components

```
src/
├── App.jsx                    # Main app, routing
├── main.jsx                   # Entry point
├── index.css                  # Global styles
│
├── components/
│   ├── Onboarding.jsx         # 4-step registration
│   │   └── State: formData, step, loading
│   │
│   ├── Dashboard.jsx          # Main dashboard
│   │   └── State: recommendations, loading
│   │
│   ├── Recommendations.jsx    # AI recommendations ⭐
│   │   └── State: recommendations, expandedId, resources
│   │
│   ├── RegionalDemand.jsx     # Market analysis
│   │   └── State: demandData, loading, error
│   │
│   └── Chat.jsx               # AI chat interface
│       └── State: messages, inputMessage, loading
│
└── services/
    └── api.js                 # API client (Axios)
```

### Backend Modules

```
backend/
├── main.py                    # FastAPI app, routes
├── models.py                  # SQLAlchemy models
├── schemas.py                 # Pydantic schemas
├── database.py                # DB configuration
├── ai_engine.py              # Recommendation engine ⭐
├── conversational_ai.py      # OpenAI integration
└── seed_data.py              # Sample data loader
```

---

## API Architecture

### RESTful API Design

```
/api/
├── /users/                    # User management
│   ├── POST   /               Create user
│   ├── GET    /{id}           Get user
│   └── PUT    /{id}           Update user
│
├── /skills/                   # Skills catalog
│   ├── GET    /               List skills
│   └── GET    /{id}           Get skill
│
├── /regional-demand/          # Market intelligence
│   └── GET    /               Get demand by region
│
├── /recommendations/          # AI recommendations ⭐
│   ├── POST   /{user_id}      Generate recommendations
│   └── GET    /{user_id}      Get recommendations
│
├── /learning-resources/       # Free resources
│   └── GET    /{skill_id}     Get resources for skill
│
├── /chat/                     # Conversational AI
│   └── POST   /               Send chat message
│
└── /analytics/                # Platform analytics
    └── GET    /overview       Get overview stats
```

### API Response Format

```json
{
  "status": "success",
  "data": { ... },
  "message": "Optional message"
}
```

### Error Response Format

```json
{
  "detail": "Error message",
  "status_code": 400
}
```

---

## AI/ML Architecture

### Recommendation Engine Pipeline

```
User Profile
     │
     ▼
┌────────────────────────┐
│ Skill Gap Analysis     │ ← Current skills vs market needs
└───────────┬────────────┘
            ▼
┌────────────────────────┐
│ Regional Demand Score  │ ← Job openings, growth trends
└───────────┬────────────┘
            ▼
┌────────────────────────┐
│ Competition Score      │ ← Supply vs demand
└───────────┬────────────┘
            ▼
┌────────────────────────┐
│ Income Uplift Calc     │ ← Salary ranges, education adjust
└───────────┬────────────┘
            ▼
┌────────────────────────┐
│ Learning Path Gen      │ ← Week-by-week roadmap
└───────────┬────────────┘
            ▼
┌────────────────────────┐
│ Explainability Layer   │ ← "Why this skill?"
└───────────┬────────────┘
            ▼
    Top 3 Recommendations
```

### Scoring Algorithm

```python
# Composite Score Calculation
final_score = (
    demand_score * 0.4 +           # 40% weight
    (100 - competition_score) * 0.3 + # 30% weight
    income_potential * 0.2 +        # 20% weight
    learning_feasibility * 0.1      # 10% weight
)
```

### Conversational AI Flow

```
User Message
     │
     ▼
┌─────────────────────┐
│ Context Enrichment  │ ← Add user profile, history
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ OpenAI GPT-3.5 API  │ ← Generate response
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ Action Detection    │ ← Identify UI actions
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ Suggestion Gen      │ ← Generate follow-ups
└──────────┬──────────┘
           ▼
    AI Response + Actions
```

---

## Data Flow

### User Onboarding Flow

```
User Input → Frontend Validation → API Call → Database Insert
                                      ↓
                                Create Session
                                      ↓
                              Generate Initial
                              Recommendations
```

### Recommendation Generation Flow

```
User Request
     ↓
Get User Profile (DB)
     ↓
Get All Skills (DB)
     ↓
Filter: Skills User Doesn't Have
     ↓
For Each Skill:
  ├─ Calculate Demand Score (regional data)
  ├─ Calculate Competition Score
  ├─ Calculate Income Uplift
  ├─ Generate Learning Path
  └─ Create Explanation
     ↓
Sort by Composite Score
     ↓
Return Top N
     ↓
Save to Database
     ↓
Return to Frontend
```

---

## Security Architecture

### Authentication (Future)
- JWT tokens
- Refresh token rotation
- Password hashing (bcrypt)

### API Security
- CORS configuration
- Rate limiting (planned)
- Input validation (Pydantic)
- SQL injection prevention (ORM)
- XSS prevention (React auto-escape)

### Data Security
- Environment variables for secrets
- No sensitive data in logs
- HTTPS only in production

---

## Scalability Considerations

### Horizontal Scaling

```
             Load Balancer
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
   API-1       API-2       API-3
      │           │           │
      └───────────┼───────────┘
                  ▼
            Database (Primary)
                  │
      ┌───────────┴───────────┐
      ▼                       ▼
  Read Replica 1        Read Replica 2
```

### Caching Strategy

- **Redis** for session storage
- **CDN** for static assets
- **API Response Caching** for regional demand

### Database Optimization

- Indexes on frequently queried columns
- Connection pooling
- Query optimization
- Pagination for large result sets

---

## Monitoring & Logging

### Application Monitoring

- Error tracking (Sentry)
- Performance monitoring (New Relic)
- Uptime monitoring (Uptime Robot)

### Logging Strategy

```
INFO:  Normal operations
WARN:  Potential issues
ERROR: Application errors
DEBUG: Development debugging
```

### Metrics to Track

- API response times
- Error rates
- User signups
- Recommendation generation time
- Database query performance

---

## Deployment Architecture

### Development Environment

```
Local Machine
├── Backend:  localhost:8000
├── Frontend: localhost:3000
└── Database: localhost:5432
```

### Production Environment

```
┌────────────────────────────┐
│   Vercel (Frontend)        │
│   - React app              │
│   - CDN distribution       │
└───────────┬────────────────┘
            │ HTTPS
┌───────────▼────────────────┐
│   Render (Backend)         │
│   - FastAPI app            │
│   - Auto-scaling           │
└───────────┬────────────────┘
            │
┌───────────▼────────────────┐
│   Supabase (Database)      │
│   - PostgreSQL             │
│   - Daily backups          │
└────────────────────────────┘
```

---

## Performance Targets

- **Page Load:** < 2 seconds
- **API Response:** < 500ms (95th percentile)
- **Time to Interactive:** < 3 seconds
- **Database Queries:** < 100ms average

---

## Disaster Recovery

### Backup Strategy
- **Database:** Daily automated backups
- **Code:** Version controlled (Git)
- **Configurations:** Environment templates

### Recovery Plan
1. Restore database from latest backup
2. Redeploy application from Git
3. Verify functionality
4. Update DNS if needed

---

## Future Architecture Enhancements

### Phase 2
- Microservices separation
- Message queue (RabbitMQ)
- Async job processing (Celery)
- Advanced caching (Redis)

### Phase 3
- Mobile apps (React Native)
- Real-time features (WebSockets)
- Machine learning pipeline
- Data warehouse for analytics

---

**This architecture supports the current MVP and is designed for easy scaling as the platform grows.**
