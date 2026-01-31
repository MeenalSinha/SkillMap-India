# Testing Guide - SkillMap India

This guide covers testing strategies and examples for the SkillMap India platform.

---

## Testing Strategy

### Testing Pyramid

```
        /\
       /  \      E2E Tests (5%)
      /____\
     /      \    Integration Tests (15%)
    /________\
   /          \  Unit Tests (80%)
  /__________\
```

---

## Quick Test Commands

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# Run all tests
./test_all.sh
```

---

## Backend Testing

### Setup Testing Environment

Create `backend/test_requirements.txt`:
```
pytest==7.4.3
pytest-cov==4.1.0
pytest-asyncio==0.21.1
httpx==0.25.2
```

Install:
```bash
cd backend
pip install -r test_requirements.txt
```

### Unit Tests

Create `backend/tests/test_ai_engine.py`:

```python
import pytest
from ai_engine import RecommendationEngine
from models import User, Skill
from database import SessionLocal

@pytest.fixture
def db():
    """Test database session"""
    db = SessionLocal()
    yield db
    db.close()

@pytest.fixture
def sample_user(db):
    """Create sample user for testing"""
    user = User(
        name="Test User",
        email="test@example.com",
        state="Maharashtra",
        district="Mumbai",
        education_level="Graduate",
        time_availability="2-4 hours/day",
        language_preference="en",
        current_skills=[]
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def test_calculate_demand_score(db, sample_user):
    """Test demand score calculation"""
    engine = RecommendationEngine(db)
    
    # Assuming skill_id=1 exists in test database
    score = engine.calculate_demand_score(
        skill_id=1,
        state="Maharashtra",
        district="Mumbai"
    )
    
    assert 0 <= score <= 100
    assert isinstance(score, float)

def test_calculate_competition_score(db, sample_user):
    """Test competition score calculation"""
    engine = RecommendationEngine(db)
    
    score = engine.calculate_competition_score(
        skill_id=1,
        state="Maharashtra"
    )
    
    assert 0 <= score <= 100
    assert isinstance(score, float)

def test_generate_recommendations(db, sample_user):
    """Test recommendation generation"""
    engine = RecommendationEngine(db)
    
    recommendations = engine.generate_recommendations(
        user=sample_user,
        top_n=3
    )
    
    assert len(recommendations) <= 3
    assert all(rec.user_id == sample_user.id for rec in recommendations)
    assert all(hasattr(rec, 'demand_score') for rec in recommendations)
    assert all(hasattr(rec, 'explanation') for rec in recommendations)

def test_income_uplift_calculation(db):
    """Test income uplift calculation"""
    engine = RecommendationEngine(db)
    
    uplift = engine.calculate_income_uplift(
        skill_id=1,
        user_education="Graduate"
    )
    
    assert 'min' in uplift
    assert 'max' in uplift
    assert uplift['min'] >= 0
    assert uplift['max'] >= uplift['min']
```

### API Tests

Create `backend/tests/test_api.py`:

```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_user():
    """Test user creation"""
    user_data = {
        "name": "Test User",
        "email": f"test{random.randint(1000, 9999)}@example.com",
        "state": "Maharashtra",
        "district": "Mumbai",
        "education_level": "Graduate",
        "time_availability": "2-4 hours/day",
        "language_preference": "en",
        "current_skills": []
    }
    
    response = client.post("/api/users/", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == user_data["name"]
    assert "id" in data

def test_get_skills():
    """Test skills endpoint"""
    response = client.get("/api/skills/")
    assert response.status_code == 200
    skills = response.json()
    assert isinstance(skills, list)
    if len(skills) > 0:
        assert "name" in skills[0]
        assert "category" in skills[0]

def test_regional_demand():
    """Test regional demand endpoint"""
    response = client.get(
        "/api/regional-demand/",
        params={"state": "Maharashtra", "district": "Mumbai"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_generate_recommendations(sample_user_id):
    """Test recommendation generation"""
    response = client.post(
        f"/api/recommendations/{sample_user_id}",
        params={"top_n": 3}
    )
    assert response.status_code == 200
    recommendations = response.json()
    assert isinstance(recommendations, list)
    assert len(recommendations) <= 3
    
    if len(recommendations) > 0:
        rec = recommendations[0]
        assert "skill_name" in rec
        assert "demand_score" in rec
        assert "explanation" in rec
```

### Run Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_ai_engine.py

# Run specific test
pytest tests/test_api.py::test_health_check

# Verbose output
pytest -v

# Stop on first failure
pytest -x
```

---

## Frontend Testing

### Setup Testing Environment

Frontend tests use Vitest (comes with Vite).

Update `frontend/package.json`:
```json
{
  "scripts": {
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:coverage": "vitest --coverage"
  },
  "devDependencies": {
    "@testing-library/react": "^14.1.2",
    "@testing-library/jest-dom": "^6.1.5",
    "@vitest/ui": "^1.0.4",
    "vitest": "^1.0.4"
  }
}
```

### Component Tests

Create `frontend/src/components/__tests__/Onboarding.test.jsx`:

```javascript
import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import Onboarding from '../Onboarding';

const renderWithRouter = (component) => {
  return render(
    <BrowserRouter>
      {component}
    </BrowserRouter>
  );
};

describe('Onboarding Component', () => {
  it('renders initial step', () => {
    const mockOnComplete = vi.fn();
    renderWithRouter(<Onboarding onComplete={mockOnComplete} />);
    
    expect(screen.getByText(/Welcome to SkillMap India/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/Full Name/i)).toBeInTheDocument();
  });

  it('validates required fields', () => {
    const mockOnComplete = vi.fn();
    renderWithRouter(<Onboarding onComplete={mockOnComplete} />);
    
    const nextButton = screen.getByText(/Next/i);
    fireEvent.click(nextButton);
    
    expect(screen.getByText(/Please fill in all required fields/i)).toBeInTheDocument();
  });

  it('progresses through steps', () => {
    const mockOnComplete = vi.fn();
    renderWithRouter(<Onboarding onComplete={mockOnComplete} />);
    
    // Fill step 1
    fireEvent.change(screen.getByLabelText(/Full Name/i), {
      target: { value: 'Test User' }
    });
    fireEvent.change(screen.getByLabelText(/Email/i), {
      target: { value: 'test@example.com' }
    });
    
    // Click next
    fireEvent.click(screen.getByText(/Next/i));
    
    // Should see step 2
    expect(screen.getByText(/Where are you located/i)).toBeInTheDocument();
  });
});
```

Create `frontend/src/services/__tests__/api.test.js`:

```javascript
import { describe, it, expect, vi, beforeEach } from 'vitest';
import axios from 'axios';
import { userAPI, skillsAPI, recommendationsAPI } from '../api';

vi.mock('axios');

describe('API Service', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('userAPI', () => {
    it('creates user successfully', async () => {
      const mockUser = { id: 1, name: 'Test User' };
      axios.create.mockReturnThis();
      axios.post.mockResolvedValue({ data: mockUser });

      const result = await userAPI.create({ name: 'Test User' });
      expect(result.data).toEqual(mockUser);
    });
  });

  describe('skillsAPI', () => {
    it('fetches skills successfully', async () => {
      const mockSkills = [{ id: 1, name: 'Digital Marketing' }];
      axios.create.mockReturnThis();
      axios.get.mockResolvedValue({ data: mockSkills });

      const result = await skillsAPI.getAll();
      expect(result.data).toEqual(mockSkills);
    });
  });
});
```

### Run Frontend Tests

```bash
cd frontend

# Run all tests
npm test

# Run with UI
npm run test:ui

# Run with coverage
npm run test:coverage

# Watch mode
npm test -- --watch
```

---

## Integration Tests

### End-to-End User Flow

Create `backend/tests/test_integration.py`:

```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_complete_user_journey():
    """Test complete user journey from signup to recommendations"""
    
    # 1. Create user
    user_data = {
        "name": "Integration Test User",
        "email": f"integration{random.randint(1000, 9999)}@example.com",
        "state": "Maharashtra",
        "district": "Mumbai",
        "education_level": "Graduate",
        "time_availability": "2-4 hours/day",
        "language_preference": "en",
        "current_skills": []
    }
    
    response = client.post("/api/users/", json=user_data)
    assert response.status_code == 201
    user = response.json()
    user_id = user["id"]
    
    # 2. Get user profile
    response = client.get(f"/api/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id
    
    # 3. Check regional demand
    response = client.get(
        "/api/regional-demand/",
        params={"state": "Maharashtra", "district": "Mumbai"}
    )
    assert response.status_code == 200
    demand_data = response.json()
    assert len(demand_data) > 0
    
    # 4. Generate recommendations
    response = client.post(
        f"/api/recommendations/{user_id}",
        params={"top_n": 3}
    )
    assert response.status_code == 200
    recommendations = response.json()
    assert len(recommendations) > 0
    
    # 5. Get learning resources for first recommended skill
    first_skill_id = recommendations[0]["skill_id"]
    response = client.get(f"/api/learning-resources/{first_skill_id}")
    assert response.status_code == 200
    resources = response.json()
    assert isinstance(resources, list)
    
    # 6. Chat with AI
    response = client.post(
        "/api/chat/",
        json={
            "user_id": user_id,
            "message": "Why should I learn this skill?"
        }
    )
    assert response.status_code == 200
    chat_response = response.json()
    assert "response" in chat_response
    assert len(chat_response["response"]) > 0
```

---

## Manual Testing Checklist

### Pre-Demo Testing

- [ ] **Onboarding Flow**
  - [ ] All 4 steps work
  - [ ] Form validation works
  - [ ] Can select all options
  - [ ] Submit creates user successfully

- [ ] **Dashboard**
  - [ ] Stats display correctly
  - [ ] Navigation works
  - [ ] Quick actions functional
  - [ ] "Low-data friendly" badge visible

- [ ] **Regional Demand**
  - [ ] Data loads for selected region
  - [ ] Charts render correctly
  - [ ] Numbers are reasonable
  - [ ] "Offline-capable" badge visible

- [ ] **Recommendations** ⭐
  - [ ] 3 recommendations generated
  - [ ] "Why This Skill?" box prominent
  - [ ] "Employability Impact" badge visible
  - [ ] Demand/competition scores shown
  - [ ] Income ranges displayed
  - [ ] Learning path expandable
  - [ ] Resources load correctly

- [ ] **Chat**
  - [ ] Can send messages
  - [ ] AI responds
  - [ ] Suggestions appear
  - [ ] Context maintained

### Browser Testing

Test in:
- [ ] Chrome (latest)
- [ ] Firefox (latest)
- [ ] Safari (if available)
- [ ] Edge (latest)
- [ ] Mobile Chrome
- [ ] Mobile Safari

### Responsive Testing

- [ ] Desktop (1920x1080)
- [ ] Laptop (1366x768)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)

---

## Performance Testing

### Load Testing

Use Apache Bench or similar:

```bash
# Test API health endpoint
ab -n 1000 -c 10 http://localhost:8000/health

# Test user creation
ab -n 100 -c 5 -p user_data.json -T application/json \
  http://localhost:8000/api/users/
```

### Frontend Performance

```bash
cd frontend

# Build and analyze
npm run build
npm run preview

# Check bundle size
npx vite-bundle-visualizer
```

---

## Security Testing

### API Security

- [ ] SQL injection prevention (using ORM)
- [ ] XSS prevention (React escapes by default)
- [ ] CSRF protection (API uses tokens)
- [ ] Rate limiting (to be implemented)
- [ ] Input validation (Pydantic schemas)

### Environment Variables

- [ ] Secrets not in code
- [ ] .env in .gitignore
- [ ] Example files provided

---

## Continuous Integration

### GitHub Actions Workflow

Create `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: |
          cd backend
          pip install -r requirements.txt
          pip install pytest pytest-cov
          pytest --cov

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: |
          cd frontend
          npm install
          npm test
```

---

## Test Coverage Goals

- Backend: >80% coverage
- Frontend: >70% coverage
- Critical paths: 100% coverage

---

## Debugging Tests

```bash
# Backend debugging
cd backend
pytest -v -s  # Verbose + print statements

# Frontend debugging
cd frontend
npm test -- --reporter=verbose
```

---

## Test Data

### Sample Test Users

```python
test_users = [
    {
        "name": "Urban User",
        "state": "Maharashtra",
        "district": "Mumbai",
        "education_level": "Graduate"
    },
    {
        "name": "Rural User",
        "state": "Rajasthan",
        "district": "Jaipur",
        "education_level": "12th"
    }
]
```

---

**For detailed testing examples, see the `tests/` directory in each component.**
