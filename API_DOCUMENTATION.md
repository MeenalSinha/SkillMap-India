# SkillMap India - API Documentation

**Base URL:** `http://localhost:8000/api` (Development)  
**Production URL:** `https://your-api-domain.com/api`

**Interactive Docs:** Visit `/docs` for Swagger UI

---

## Authentication

Currently, the API does not require authentication for MVP. Future versions will implement JWT-based authentication.

---

## Endpoints

### Health Check

#### GET /health

Check if the API is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "SkillMap India API"
}
```

---

## User Management

### Create User

#### POST /api/users/

Create a new user profile (onboarding).

**Request Body:**
```json
{
  "name": "Priya Sharma",
  "email": "priya@example.com",
  "phone": "+91-9876543210",
  "state": "Rajasthan",
  "district": "Jaipur",
  "education_level": "Graduate",
  "time_availability": "2-4 hours/day",
  "language_preference": "en",
  "current_skills": []
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "name": "Priya Sharma",
  "email": "priya@example.com",
  "state": "Rajasthan",
  "district": "Jaipur",
  "education_level": "Graduate",
  "time_availability": "2-4 hours/day",
  "language_preference": "en",
  "current_skills": [],
  "created_at": "2026-01-28T10:30:00Z"
}
```

**Error Responses:**
- `400 Bad Request`: User with email already exists
- `422 Unprocessable Entity`: Invalid input data

---

### Get User

#### GET /api/users/{user_id}

Get user profile by ID.

**Parameters:**
- `user_id` (path, integer, required): User ID

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Priya Sharma",
  "email": "priya@example.com",
  "state": "Rajasthan",
  "district": "Jaipur",
  "education_level": "Graduate",
  "time_availability": "2-4 hours/day",
  "language_preference": "en",
  "current_skills": ["Digital Marketing"],
  "created_at": "2026-01-28T10:30:00Z"
}
```

**Error Responses:**
- `404 Not Found`: User not found

---

### Update User

#### PUT /api/users/{user_id}

Update user profile.

**Parameters:**
- `user_id` (path, integer, required): User ID

**Request Body:** Same as Create User

**Response:** `200 OK` (Updated user object)

---

## Skills

### List Skills

#### GET /api/skills/

Get all available skills.

**Query Parameters:**
- `category` (optional, string): Filter by category
- `difficulty` (optional, string): Filter by difficulty level

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Digital Marketing",
    "category": "Marketing",
    "description": "Promote products/services online",
    "difficulty_level": "Beginner",
    "avg_learning_duration_days": 30
  },
  {
    "id": 2,
    "name": "Python Programming",
    "category": "Technology",
    "description": "Learn Python for development",
    "difficulty_level": "Beginner",
    "avg_learning_duration_days": 60
  }
]
```

---

### Get Skill

#### GET /api/skills/{skill_id}

Get detailed information about a specific skill.

**Parameters:**
- `skill_id` (path, integer, required): Skill ID

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Digital Marketing",
  "category": "Marketing",
  "description": "Promote products/services online using social media, SEO, email marketing",
  "difficulty_level": "Beginner",
  "avg_learning_duration_days": 30
}
```

---

## Regional Demand

### Get Regional Demand

#### GET /api/regional-demand/

Get skills in demand for a specific region.

**Query Parameters:**
- `state` (required, string): State name
- `district` (optional, string): District name

**Response:** `200 OK`
```json
[
  {
    "skill_name": "Digital Marketing",
    "job_title": "Digital Marketing Executive",
    "demand_score": 85.5,
    "openings_count": 150,
    "growth_trend": "Growing",
    "avg_salary_min": 20000,
    "avg_salary_max": 40000
  },
  {
    "skill_name": "Python Programming",
    "job_title": "Python Developer",
    "demand_score": 78.2,
    "openings_count": 95,
    "growth_trend": "Growing",
    "avg_salary_min": 30000,
    "avg_salary_max": 55000
  }
]
```

---

## Recommendations

### Generate Recommendations

#### POST /api/recommendations/{user_id}

Generate personalized skill recommendations for a user.

**Parameters:**
- `user_id` (path, integer, required): User ID
- `top_n` (query, integer, optional, default=3): Number of recommendations

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "skill_id": 5,
    "skill_name": "Digital Marketing",
    "priority": 1,
    "demand_score": 85.5,
    "competition_score": 25.3,
    "income_uplift_min": 20000,
    "income_uplift_max": 40000,
    "learning_path": [
      {
        "week": 1,
        "title": "Fundamentals of Digital Marketing",
        "duration_days": 7,
        "objectives": [
          "Understand core concepts",
          "Complete foundational exercises"
        ],
        "resources": "Free online courses"
      }
    ],
    "explanation": "**Why we recommend this skill:**\n\n🔥 **High demand** in Jaipur, Rajasthan (Score: 85/100)\n✨ **Low competition** (Score: 25/100)\n💰 **Income potential**: ₹20,000 - ₹40,000 per month",
    "expected_job_roles": [
      "Digital Marketing Executive",
      "Social Media Manager"
    ],
    "time_to_employability_days": 30
  }
]
```

---

### Get Recommendations

#### GET /api/recommendations/{user_id}

Get existing recommendations for a user.

**Parameters:**
- `user_id` (path, integer, required): User ID

**Response:** `200 OK` (Same format as Generate Recommendations)

---

## Learning Resources

### Get Learning Resources

#### GET /api/learning-resources/{skill_id}

Get learning resources for a specific skill.

**Parameters:**
- `skill_id` (path, integer, required): Skill ID

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "title": "Complete Digital Marketing Course",
    "url": "https://www.coursera.org/...",
    "platform": "Coursera",
    "duration_hours": 30,
    "cost": "Free",
    "language": "en",
    "difficulty": "Beginner"
  },
  {
    "id": 2,
    "title": "Digital Marketing Fundamentals",
    "url": "https://www.youtube.com/...",
    "platform": "YouTube",
    "duration_hours": 20,
    "cost": "Free",
    "language": "hi",
    "difficulty": "Beginner"
  }
]
```

---

## Conversational AI

### Chat with AI

#### POST /api/chat/

Send a message to the conversational AI.

**Request Body:**
```json
{
  "user_id": 1,
  "message": "What should I learn to get a job quickly?",
  "context": {
    "history": [
      {
        "role": "user",
        "content": "Hello"
      },
      {
        "role": "assistant",
        "content": "Hi! How can I help you?"
      }
    ]
  }
}
```

**Response:** `200 OK`
```json
{
  "response": "Based on your profile in Jaipur, I recommend learning Digital Marketing. It has high demand in your area with 150+ job openings, can be learned in 30 days, and offers salaries between ₹20,000-₹40,000 per month.",
  "suggestions": [
    "Tell me more about Digital Marketing",
    "What are the learning resources?",
    "How long will it take to get a job?"
  ],
  "action": "show_recommendations"
}
```

**Actions:**
- `show_recommendations`: Navigate to recommendations page
- `show_regional_demand`: Navigate to regional demand page
- `show_resources`: Navigate to resources page
- `null`: No specific action

---

## Analytics

### Get Analytics Overview

#### GET /api/analytics/overview

Get platform analytics (for admin/monitoring).

**Response:** `200 OK`
```json
{
  "total_users": 1500,
  "total_recommendations": 4200,
  "top_recommended_skills": [
    {
      "skill": "Digital Marketing",
      "count": 450
    },
    {
      "skill": "Python Programming",
      "count": 380
    }
  ]
}
```

---

## Error Responses

All endpoints may return these error responses:

### 400 Bad Request
```json
{
  "detail": "Invalid input data"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 422 Unprocessable Entity
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. Future versions will include:
- 100 requests per minute per IP
- 1000 requests per hour per user

---

## CORS

CORS is enabled for development:
- Allowed Origins: `http://localhost:3000`, `http://localhost:5173`
- Allowed Methods: All
- Allowed Headers: All

For production, configure specific origins in environment variables.

---

## Data Types

### Education Levels
- "10th or below"
- "12th"
- "Diploma"
- "Graduate"
- "Postgraduate"
- "Others"

### Time Availability
- "1-2 hours/day"
- "2-4 hours/day"
- "4-6 hours/day"
- "Full-time (6+ hours/day)"

### Difficulty Levels
- "Beginner"
- "Intermediate"
- "Advanced"

### Growth Trends
- "Growing"
- "Stable"
- "Declining"

---

## Examples

### Complete User Flow

```bash
# 1. Create user
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Priya Sharma",
    "email": "priya@example.com",
    "state": "Rajasthan",
    "district": "Jaipur",
    "education_level": "Graduate",
    "time_availability": "2-4 hours/day",
    "language_preference": "en",
    "current_skills": []
  }'

# 2. Get regional demand
curl http://localhost:8000/api/regional-demand/?state=Rajasthan&district=Jaipur

# 3. Generate recommendations
curl -X POST http://localhost:8000/api/recommendations/1?top_n=3

# 4. Get learning resources for a skill
curl http://localhost:8000/api/learning-resources/5

# 5. Chat with AI
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Why should I learn Digital Marketing?"
  }'
```

---

## Testing

Use the interactive documentation at `/docs` to test all endpoints with a user-friendly interface.

---

**For support or questions about the API, please refer to the main documentation or open an issue on GitHub.**
