from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    state = Column(String, nullable=False)
    district = Column(String, nullable=False)
    education_level = Column(String, nullable=False)
    time_availability = Column(String)
    language_preference = Column(String, default="en")
    current_skills = Column(JSON)  # List of skills
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    assessments = relationship("SkillAssessment", back_populates="user")
    recommendations = relationship("Recommendation", back_populates="user")

class Skill(Base):
    __tablename__ = "skills"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False, index=True)
    category = Column(String)  # Tech, Digital Marketing, Design, etc.
    description = Column(Text)
    difficulty_level = Column(String)  # Beginner, Intermediate, Advanced
    avg_learning_duration_days = Column(Integer)  # Days to learn
    created_at = Column(DateTime, default=datetime.utcnow)
    
    job_mappings = relationship("JobSkillMapping", back_populates="skill")
    learning_resources = relationship("LearningResource", back_populates="skill")

class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    sector = Column(String)
    experience_required = Column(String)
    avg_salary_min = Column(Integer)
    avg_salary_max = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    skill_mappings = relationship("JobSkillMapping", back_populates="job")
    regional_demand = relationship("RegionalJobDemand", back_populates="job")

class Region(Base):
    __tablename__ = "regions"
    
    id = Column(Integer, primary_key=True, index=True)
    state = Column(String, nullable=False, index=True)
    district = Column(String, nullable=False, index=True)
    population = Column(Integer)
    urban_rural = Column(String)  # Urban, Semi-urban, Rural
    created_at = Column(DateTime, default=datetime.utcnow)
    
    job_demand = relationship("RegionalJobDemand", back_populates="region")

class JobSkillMapping(Base):
    __tablename__ = "job_skill_mappings"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    skill_id = Column(Integer, ForeignKey("skills.id"))
    importance = Column(String)  # Critical, Important, Nice-to-have
    
    job = relationship("Job", back_populates="skill_mappings")
    skill = relationship("Skill", back_populates="job_mappings")

class RegionalJobDemand(Base):
    __tablename__ = "regional_job_demand"
    
    id = Column(Integer, primary_key=True, index=True)
    region_id = Column(Integer, ForeignKey("regions.id"))
    job_id = Column(Integer, ForeignKey("jobs.id"))
    demand_score = Column(Float)  # 0-100
    openings_count = Column(Integer)
    growth_trend = Column(String)  # Growing, Stable, Declining
    last_updated = Column(DateTime, default=datetime.utcnow)
    
    region = relationship("Region", back_populates="job_demand")
    job = relationship("Job", back_populates="regional_demand")

class LearningResource(Base):
    __tablename__ = "learning_resources"
    
    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"))
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)
    platform = Column(String)  # Coursera, YouTube, NPTEL, etc.
    duration_hours = Column(Integer)
    cost = Column(String, default="Free")
    language = Column(String, default="en")
    difficulty = Column(String)
    
    skill = relationship("Skill", back_populates="learning_resources")

class SkillAssessment(Base):
    __tablename__ = "skill_assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    assessment_data = Column(JSON)  # Stores answers and scores
    aptitude_score = Column(Float)
    skill_gaps = Column(JSON)  # List of missing skills
    assessed_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="assessments")

class Recommendation(Base):
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    skill_id = Column(Integer, ForeignKey("skills.id"))
    priority = Column(Integer)  # 1 = highest priority
    demand_score = Column(Float)
    competition_score = Column(Float)
    income_uplift_min = Column(Integer)
    income_uplift_max = Column(Integer)
    learning_path = Column(JSON)  # Structured learning roadmap
    explanation = Column(Text)  # Why this skill was recommended
    expected_job_roles = Column(JSON)  # List of jobs
    time_to_employability_days = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="recommendations")
