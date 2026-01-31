from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import uvicorn

from database import get_db, init_db
from models import User, Skill, Job, Region, RegionalJobDemand, LearningResource, Recommendation
from schemas import (
    UserCreate, UserResponse, SkillResponse, JobResponse,
    AssessmentCreate, AssessmentResponse, RecommendationResponse,
    RegionalDemandResponse, LearningResourceResponse,
    ChatRequest, ChatResponse
)
from ai_engine import RecommendationEngine
from conversational_ai import ConversationalAI

# Initialize FastAPI app
app = FastAPI(
    title="SkillMap India API",
    description="AI-powered employability intelligence system for Indian youth",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize AI services
conversational_ai = ConversationalAI()

@app.on_event("startup")
def startup_event():
    """Initialize database on startup"""
    init_db()
    print("Database initialized successfully")

# ============= USER ENDPOINTS =============

@app.post("/api/users/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Create a new user profile
    This is the onboarding endpoint
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )
    
    # Create new user
    db_user = User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        state=user.state,
        district=user.district,
        education_level=user.education_level,
        time_availability=user.time_availability,
        language_preference=user.language_preference,
        current_skills=user.current_skills
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@app.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user profile by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@app.put("/api/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_update: UserCreate, db: Session = Depends(get_db)):
    """Update user profile"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update fields
    for field, value in user_update.dict().items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user

# ============= SKILL ENDPOINTS =============

@app.get("/api/skills/", response_model=List[SkillResponse])
def get_all_skills(
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all skills with optional filters"""
    query = db.query(Skill)
    
    if category:
        query = query.filter(Skill.category == category)
    if difficulty:
        query = query.filter(Skill.difficulty_level == difficulty)
    
    skills = query.all()
    return skills

@app.get("/api/skills/{skill_id}", response_model=SkillResponse)
def get_skill(skill_id: int, db: Session = Depends(get_db)):
    """Get skill details by ID"""
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    return skill

# ============= REGIONAL DEMAND ENDPOINTS =============

@app.get("/api/regional-demand/", response_model=List[RegionalDemandResponse])
def get_regional_demand(
    state: str,
    district: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get in-demand skills for a specific region
    This is a KEY FEATURE for showing market alignment
    """
    # Query regional demand
    query = db.query(RegionalJobDemand).join(Region).join(Job)
    query = query.filter(Region.state == state)
    
    if district:
        query = query.filter(Region.district == district)
    
    # Order by demand score
    demand_data = query.order_by(RegionalJobDemand.demand_score.desc()).limit(10).all()
    
    # Format response
    results = []
    for demand in demand_data:
        # Get skills for this job
        job_skills = db.query(Skill).join(
            JobSkillMapping
        ).filter(
            JobSkillMapping.job_id == demand.job_id
        ).all()
        
        for skill in job_skills:
            results.append(RegionalDemandResponse(
                skill_name=skill.name,
                job_title=demand.job.title,
                demand_score=demand.demand_score,
                openings_count=demand.openings_count,
                growth_trend=demand.growth_trend,
                avg_salary_min=demand.job.avg_salary_min,
                avg_salary_max=demand.job.avg_salary_max
            ))
    
    return results[:10]

# ============= RECOMMENDATION ENDPOINTS =============

@app.post("/api/recommendations/{user_id}", response_model=List[RecommendationResponse])
def generate_user_recommendations(
    user_id: int,
    top_n: int = 3,
    db: Session = Depends(get_db)
):
    """
    Generate personalized skill recommendations for a user
    This is the CORE AI FEATURE
    """
    # Get user
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Initialize recommendation engine
    engine = RecommendationEngine(db)
    
    # Generate recommendations
    recommendations = engine.generate_recommendations(user, top_n)
    
    # Save recommendations to database
    for rec in recommendations:
        db.add(rec)
    db.commit()
    
    # Format response
    response = []
    for rec in recommendations:
        skill = db.query(Skill).filter(Skill.id == rec.skill_id).first()
        response.append(RecommendationResponse(
            id=rec.id,
            skill_id=rec.skill_id,
            skill_name=skill.name,
            priority=rec.priority,
            demand_score=rec.demand_score,
            competition_score=rec.competition_score,
            income_uplift_min=rec.income_uplift_min,
            income_uplift_max=rec.income_uplift_max,
            learning_path=rec.learning_path,
            explanation=rec.explanation,
            expected_job_roles=rec.expected_job_roles,
            time_to_employability_days=rec.time_to_employability_days
        ))
    
    return response

@app.get("/api/recommendations/{user_id}", response_model=List[RecommendationResponse])
def get_user_recommendations(user_id: int, db: Session = Depends(get_db)):
    """Get existing recommendations for a user"""
    recommendations = db.query(Recommendation).filter(
        Recommendation.user_id == user_id
    ).order_by(Recommendation.priority).all()
    
    response = []
    for rec in recommendations:
        skill = db.query(Skill).filter(Skill.id == rec.skill_id).first()
        response.append(RecommendationResponse(
            id=rec.id,
            skill_id=rec.skill_id,
            skill_name=skill.name,
            priority=rec.priority,
            demand_score=rec.demand_score,
            competition_score=rec.competition_score,
            income_uplift_min=rec.income_uplift_min,
            income_uplift_max=rec.income_uplift_max,
            learning_path=rec.learning_path,
            explanation=rec.explanation,
            expected_job_roles=rec.expected_job_roles,
            time_to_employability_days=rec.time_to_employability_days
        ))
    
    return response

# ============= LEARNING RESOURCES ENDPOINTS =============

@app.get("/api/learning-resources/{skill_id}", response_model=List[LearningResourceResponse])
def get_learning_resources(skill_id: int, db: Session = Depends(get_db)):
    """Get learning resources for a specific skill"""
    resources = db.query(LearningResource).filter(
        LearningResource.skill_id == skill_id
    ).all()
    
    return resources

# ============= CONVERSATIONAL AI ENDPOINTS =============

@app.post("/api/chat/", response_model=ChatResponse)
def chat_with_ai(chat_request: ChatRequest, db: Session = Depends(get_db)):
    """
    Conversational AI endpoint
    Users can ask questions and get guidance
    """
    # Get user context
    user = db.query(User).filter(User.id == chat_request.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user_context = {
        "state": user.state,
        "district": user.district,
        "education_level": user.education_level,
        "current_skills": user.current_skills or [],
        "time_availability": user.time_availability
    }
    
    # Get AI response
    response = conversational_ai.chat(
        user_message=chat_request.message,
        user_context=user_context,
        conversation_history=chat_request.context.get("history", []) if chat_request.context else None
    )
    
    return ChatResponse(**response)

# ============= ANALYTICS ENDPOINTS =============

@app.get("/api/analytics/overview")
def get_analytics_overview(db: Session = Depends(get_db)):
    """Get platform analytics overview"""
    total_users = db.query(User).count()
    total_recommendations = db.query(Recommendation).count()
    
    # Get top skills
    top_skills = db.query(Skill.name, db.func.count(Recommendation.id).label('count'))\
        .join(Recommendation)\
        .group_by(Skill.name)\
        .order_by(db.func.count(Recommendation.id).desc())\
        .limit(5)\
        .all()
    
    return {
        "total_users": total_users,
        "total_recommendations": total_recommendations,
        "top_recommended_skills": [{"skill": s[0], "count": s[1]} for s in top_skills]
    }

# ============= HEALTH CHECK =============

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "SkillMap India API"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
