import pandas as pd
import numpy as np
from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import User, Skill, Job, RegionalJobDemand, JobSkillMapping, Recommendation
from sklearn.preprocessing import MinMaxScaler
import json

class RecommendationEngine:
    """
    Core AI engine for skill recommendations based on:
    - Regional demand
    - User profile
    - Skill gaps
    - Income potential
    - Learning difficulty
    """
    
    def __init__(self, db: Session):
        self.db = db
        
    def calculate_demand_score(self, skill_id: int, state: str, district: str) -> float:
        """
        Calculate demand score for a skill in a specific region
        Returns score 0-100
        """
        # Get regional job demand data
        regional_demand = self.db.query(RegionalJobDemand).join(
            Job
        ).join(
            JobSkillMapping
        ).filter(
            JobSkillMapping.skill_id == skill_id
        ).all()
        
        if not regional_demand:
            return 0.0
        
        # Calculate weighted demand score
        total_score = 0
        total_weight = 0
        
        for demand in regional_demand:
            weight = 1.0
            if demand.region.state == state:
                weight += 2.0
            if demand.region.district == district:
                weight += 3.0
                
            total_score += demand.demand_score * weight
            total_weight += weight
        
        return min(total_score / total_weight if total_weight > 0 else 0, 100.0)
    
    def calculate_competition_score(self, skill_id: int, state: str) -> float:
        """
        Calculate competition score (lower is better)
        Based on number of people with this skill vs demand
        """
        # Count users with this skill in the region
        users_with_skill = self.db.query(User).filter(
            User.state == state,
            User.current_skills.contains([skill_id])
        ).count()
        
        # Get total demand
        demand = self.calculate_demand_score(skill_id, state, "")
        
        if demand == 0:
            return 100.0
        
        # Competition = supply / demand (normalized)
        competition = (users_with_skill / demand) * 10
        return min(competition, 100.0)
    
    def calculate_income_uplift(self, skill_id: int, user_education: str) -> Dict[str, int]:
        """
        Estimate income uplift from learning this skill
        """
        # Get jobs requiring this skill
        job_mappings = self.db.query(JobSkillMapping).filter(
            JobSkillMapping.skill_id == skill_id,
            JobSkillMapping.importance.in_(["Critical", "Important"])
        ).all()
        
        if not job_mappings:
            return {"min": 0, "max": 0}
        
        salaries_min = []
        salaries_max = []
        
        for mapping in job_mappings:
            job = mapping.job
            # Adjust for education level
            multiplier = 1.0
            if user_education in ["Graduate", "Postgraduate"]:
                multiplier = 1.2
            elif user_education in ["12th", "Diploma"]:
                multiplier = 0.9
            else:
                multiplier = 0.7
                
            salaries_min.append(int(job.avg_salary_min * multiplier))
            salaries_max.append(int(job.avg_salary_max * multiplier))
        
        return {
            "min": int(np.percentile(salaries_min, 25)),
            "max": int(np.percentile(salaries_max, 75))
        }
    
    def identify_skill_gaps(self, user: User) -> List[int]:
        """
        Identify skills user doesn't have but should learn
        based on their profile and regional demand
        """
        # Get all skills
        all_skills = self.db.query(Skill).all()
        
        # Filter out skills user already has
        current_skill_ids = user.current_skills or []
        gap_skills = [
            skill for skill in all_skills 
            if skill.id not in current_skill_ids
        ]
        
        # Score each skill
        scored_skills = []
        for skill in gap_skills:
            demand = self.calculate_demand_score(
                skill.id, user.state, user.district
            )
            competition = self.calculate_competition_score(skill.id, user.state)
            
            # Overall gap score (higher demand, lower competition = better)
            gap_score = demand - (competition * 0.5)
            
            scored_skills.append({
                "skill_id": skill.id,
                "gap_score": gap_score
            })
        
        # Sort by gap score
        scored_skills.sort(key=lambda x: x["gap_score"], reverse=True)
        
        # Return top skill IDs
        return [s["skill_id"] for s in scored_skills[:10]]
    
    def generate_learning_path(self, skill: Skill, user: User) -> List[Dict[str, Any]]:
        """
        Generate a structured 30-60 day learning roadmap
        """
        total_days = skill.avg_learning_duration_days
        
        # Create weekly milestones
        weeks = (total_days + 6) // 7  # Round up to nearest week
        
        learning_path = []
        
        # Week 1: Fundamentals
        learning_path.append({
            "week": 1,
            "title": f"Fundamentals of {skill.name}",
            "duration_days": min(7, total_days),
            "objectives": [
                f"Understand core concepts of {skill.name}",
                "Complete foundational exercises",
                "Set up required tools/environment"
            ],
            "resources": "Free online courses and tutorials"
        })
        
        # Middle weeks: Skill building
        for week in range(2, weeks):
            learning_path.append({
                "week": week,
                "title": f"Building {skill.name} Skills",
                "duration_days": 7,
                "objectives": [
                    "Hands-on projects",
                    "Practice real-world scenarios",
                    "Build portfolio piece"
                ],
                "resources": "Project-based learning"
            })
        
        # Final week: Job readiness
        if weeks > 1:
            learning_path.append({
                "week": weeks,
                "title": "Job Readiness & Portfolio",
                "duration_days": total_days - (7 * (weeks - 1)),
                "objectives": [
                    "Complete capstone project",
                    "Prepare portfolio",
                    "Practice interviews"
                ],
                "resources": "Mock projects and assessments"
            })
        
        return learning_path
    
    def explain_recommendation(
        self, 
        skill: Skill, 
        user: User, 
        demand_score: float,
        competition_score: float,
        income_uplift: Dict[str, int]
    ) -> str:
        """
        Generate human-readable explanation for why this skill was recommended
        """
        reasons = []
        
        # Demand reason
        if demand_score >= 70:
            reasons.append(
                f"🔥 **High demand** in {user.district}, {user.state} (Score: {demand_score:.0f}/100)"
            )
        elif demand_score >= 40:
            reasons.append(
                f"📈 **Growing demand** in your region (Score: {demand_score:.0f}/100)"
            )
        
        # Competition reason
        if competition_score <= 30:
            reasons.append(
                f"✨ **Low competition** - fewer people have this skill (Score: {competition_score:.0f}/100)"
            )
        elif competition_score <= 60:
            reasons.append(
                f"⚖️ **Moderate competition** (Score: {competition_score:.0f}/100)"
            )
        
        # Income reason
        if income_uplift["max"] > 0:
            reasons.append(
                f"💰 **Income potential**: ₹{income_uplift['min']:,} - ₹{income_uplift['max']:,} per month"
            )
        
        # Learning time reason
        if skill.avg_learning_duration_days <= 45:
            reasons.append(
                f"⏱️ **Quick to learn**: Can be job-ready in {skill.avg_learning_duration_days} days"
            )
        
        # Education fit
        if skill.difficulty_level == "Beginner" or (
            skill.difficulty_level == "Intermediate" and 
            user.education_level in ["Graduate", "Postgraduate", "12th", "Diploma"]
        ):
            reasons.append(
                f"🎓 **Good fit** for your {user.education_level} background"
            )
        
        explanation = "**Why we recommend this skill:**\n\n" + "\n".join(reasons)
        
        if not reasons:
            explanation = "This skill shows potential based on current market trends."
        
        return explanation
    
    def get_expected_job_roles(self, skill_id: int) -> List[str]:
        """
        Get list of job roles that require this skill
        """
        job_mappings = self.db.query(JobSkillMapping).filter(
            JobSkillMapping.skill_id == skill_id
        ).all()
        
        job_titles = [mapping.job.title for mapping in job_mappings]
        return list(set(job_titles))[:5]  # Top 5 unique roles
    
    def generate_recommendations(
        self, 
        user: User, 
        top_n: int = 3
    ) -> List[Recommendation]:
        """
        Main method to generate personalized skill recommendations
        """
        # Identify skill gaps
        gap_skill_ids = self.identify_skill_gaps(user)
        
        recommendations = []
        
        for priority, skill_id in enumerate(gap_skill_ids[:top_n], start=1):
            skill = self.db.query(Skill).filter(Skill.id == skill_id).first()
            
            if not skill:
                continue
            
            # Calculate all metrics
            demand_score = self.calculate_demand_score(
                skill.id, user.state, user.district
            )
            competition_score = self.calculate_competition_score(
                skill.id, user.state
            )
            income_uplift = self.calculate_income_uplift(
                skill.id, user.education_level
            )
            learning_path = self.generate_learning_path(skill, user)
            explanation = self.explain_recommendation(
                skill, user, demand_score, competition_score, income_uplift
            )
            job_roles = self.get_expected_job_roles(skill.id)
            
            # Create recommendation
            recommendation = Recommendation(
                user_id=user.id,
                skill_id=skill.id,
                priority=priority,
                demand_score=demand_score,
                competition_score=competition_score,
                income_uplift_min=income_uplift["min"],
                income_uplift_max=income_uplift["max"],
                learning_path=learning_path,
                explanation=explanation,
                expected_job_roles=job_roles,
                time_to_employability_days=skill.avg_learning_duration_days
            )
            
            recommendations.append(recommendation)
        
        return recommendations
