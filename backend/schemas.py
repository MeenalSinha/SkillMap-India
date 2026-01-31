from pydantic import BaseModel, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime

# User Schemas
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    state: str
    district: str
    education_level: str
    time_availability: str
    language_preference: str = "en"
    current_skills: List[str] = []

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    state: str
    district: str
    education_level: str
    time_availability: str
    language_preference: str
    current_skills: List[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Skill Schemas
class SkillBase(BaseModel):
    name: str
    category: Optional[str] = None
    description: Optional[str] = None
    difficulty_level: str
    avg_learning_duration_days: int

class SkillResponse(SkillBase):
    id: int
    
    class Config:
        from_attributes = True

# Job Schemas
class JobBase(BaseModel):
    title: str
    sector: str
    experience_required: str
    avg_salary_min: int
    avg_salary_max: int
    description: Optional[str] = None

class JobResponse(JobBase):
    id: int
    
    class Config:
        from_attributes = True

# Skill Assessment Schema
class AssessmentCreate(BaseModel):
    user_id: int
    assessment_data: Dict[str, Any]

class AssessmentResponse(BaseModel):
    id: int
    user_id: int
    aptitude_score: float
    skill_gaps: List[str]
    assessed_at: datetime
    
    class Config:
        from_attributes = True

# Recommendation Schema
class RecommendationResponse(BaseModel):
    id: int
    skill_id: int
    skill_name: str
    priority: int
    demand_score: float
    competition_score: float
    income_uplift_min: int
    income_uplift_max: int
    learning_path: List[Dict[str, Any]]
    explanation: str
    expected_job_roles: List[str]
    time_to_employability_days: int
    
    class Config:
        from_attributes = True

# Regional Demand Schema
class RegionalDemandResponse(BaseModel):
    skill_name: str
    job_title: str
    demand_score: float
    openings_count: int
    growth_trend: str
    avg_salary_min: int
    avg_salary_max: int

# Learning Resource Schema
class LearningResourceResponse(BaseModel):
    id: int
    title: str
    url: str
    platform: str
    duration_hours: int
    cost: str
    language: str
    difficulty: str
    
    class Config:
        from_attributes = True

# Chat Request Schema
class ChatRequest(BaseModel):
    user_id: int
    message: str
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    response: str
    suggestions: Optional[List[str]] = None
    action: Optional[str] = None
