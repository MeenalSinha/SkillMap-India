"""
Database seeding script
Populates the database with sample data for demonstration
"""
from database import SessionLocal, init_db
from models import Skill, Job, Region, JobSkillMapping, RegionalJobDemand, LearningResource
import random

def seed_database():
    """Seed database with sample data"""
    db = SessionLocal()
    
    try:
        print("Initializing database...")
        init_db()
        
        print("Seeding Skills...")
        skills_data = [
            # Digital Marketing
            {"name": "Digital Marketing", "category": "Marketing", "description": "Promote products/services online using social media, SEO, email marketing", "difficulty_level": "Beginner", "avg_learning_duration_days": 30},
            {"name": "Social Media Marketing", "category": "Marketing", "description": "Manage and grow social media presence for brands", "difficulty_level": "Beginner", "avg_learning_duration_days": 21},
            {"name": "SEO (Search Engine Optimization)", "category": "Marketing", "description": "Optimize websites to rank higher in search results", "difficulty_level": "Intermediate", "avg_learning_duration_days": 45},
            
            # Tech Skills
            {"name": "Python Programming", "category": "Technology", "description": "Learn Python for web development, data analysis, automation", "difficulty_level": "Beginner", "avg_learning_duration_days": 60},
            {"name": "Web Development (HTML/CSS/JS)", "category": "Technology", "description": "Build websites and web applications", "difficulty_level": "Beginner", "avg_learning_duration_days": 45},
            {"name": "Data Entry & Excel", "category": "Technology", "description": "Manage data using Excel and other tools", "difficulty_level": "Beginner", "avg_learning_duration_days": 15},
            {"name": "WordPress Development", "category": "Technology", "description": "Create and manage WordPress websites", "difficulty_level": "Beginner", "avg_learning_duration_days": 30},
            
            # Design
            {"name": "Graphic Design", "category": "Design", "description": "Create visual content using tools like Canva, Photoshop", "difficulty_level": "Beginner", "avg_learning_duration_days": 30},
            {"name": "Video Editing", "category": "Design", "description": "Edit videos for social media, YouTube, marketing", "difficulty_level": "Beginner", "avg_learning_duration_days": 30},
            {"name": "UI/UX Design", "category": "Design", "description": "Design user interfaces and experiences for apps/websites", "difficulty_level": "Intermediate", "avg_learning_duration_days": 60},
            
            # Business & Finance
            {"name": "Tally ERP", "category": "Finance", "description": "Accounting software widely used in India", "difficulty_level": "Beginner", "avg_learning_duration_days": 20},
            {"name": "Customer Service", "category": "Business", "description": "Handle customer inquiries and support", "difficulty_level": "Beginner", "avg_learning_duration_days": 15},
            {"name": "Sales & Negotiation", "category": "Business", "description": "Selling skills for business development", "difficulty_level": "Beginner", "avg_learning_duration_days": 21},
            
            # Emerging Skills
            {"name": "Content Writing", "category": "Writing", "description": "Write blogs, articles, web content", "difficulty_level": "Beginner", "avg_learning_duration_days": 25},
            {"name": "E-commerce Management", "category": "Business", "description": "Manage online stores on platforms like Amazon, Flipkart", "difficulty_level": "Beginner", "avg_learning_duration_days": 30},
        ]
        
        skills = []
        for skill_data in skills_data:
            skill = Skill(**skill_data)
            db.add(skill)
            skills.append(skill)
        db.commit()
        print(f"✓ Added {len(skills)} skills")
        
        print("Seeding Jobs...")
        jobs_data = [
            {"title": "Digital Marketing Executive", "sector": "Marketing", "experience_required": "0-2 years", "avg_salary_min": 15000, "avg_salary_max": 30000, "description": "Manage digital marketing campaigns"},
            {"title": "Social Media Manager", "sector": "Marketing", "experience_required": "0-2 years", "avg_salary_min": 18000, "avg_salary_max": 35000, "description": "Handle social media accounts"},
            {"title": "SEO Specialist", "sector": "Marketing", "experience_required": "1-3 years", "avg_salary_min": 20000, "avg_salary_max": 40000, "description": "Optimize websites for search engines"},
            {"title": "Python Developer", "sector": "Technology", "experience_required": "0-2 years", "avg_salary_min": 25000, "avg_salary_max": 50000, "description": "Develop applications using Python"},
            {"title": "Web Developer", "sector": "Technology", "experience_required": "0-2 years", "avg_salary_min": 20000, "avg_salary_max": 45000, "description": "Build and maintain websites"},
            {"title": "Data Entry Operator", "sector": "Technology", "experience_required": "0-1 years", "avg_salary_min": 10000, "avg_salary_max": 18000, "description": "Enter and manage data"},
            {"title": "WordPress Developer", "sector": "Technology", "experience_required": "0-2 years", "avg_salary_min": 18000, "avg_salary_max": 35000, "description": "Build WordPress websites"},
            {"title": "Graphic Designer", "sector": "Design", "experience_required": "0-2 years", "avg_salary_min": 15000, "avg_salary_max": 30000, "description": "Create visual designs"},
            {"title": "Video Editor", "sector": "Design", "experience_required": "0-2 years", "avg_salary_min": 18000, "avg_salary_max": 35000, "description": "Edit video content"},
            {"title": "UI/UX Designer", "sector": "Design", "experience_required": "1-3 years", "avg_salary_min": 25000, "avg_salary_max": 50000, "description": "Design user interfaces"},
            {"title": "Accountant", "sector": "Finance", "experience_required": "0-2 years", "avg_salary_min": 15000, "avg_salary_max": 28000, "description": "Manage accounts using Tally"},
            {"title": "Customer Service Representative", "sector": "Business", "experience_required": "0-1 years", "avg_salary_min": 12000, "avg_salary_max": 22000, "description": "Handle customer support"},
            {"title": "Sales Executive", "sector": "Business", "experience_required": "0-2 years", "avg_salary_min": 15000, "avg_salary_max": 35000, "description": "Generate sales"},
            {"title": "Content Writer", "sector": "Writing", "experience_required": "0-2 years", "avg_salary_min": 15000, "avg_salary_max": 30000, "description": "Write content for websites"},
            {"title": "E-commerce Manager", "sector": "Business", "experience_required": "1-3 years", "avg_salary_min": 20000, "avg_salary_max": 40000, "description": "Manage online stores"},
        ]
        
        jobs = []
        for job_data in jobs_data:
            job = Job(**job_data)
            db.add(job)
            jobs.append(job)
        db.commit()
        print(f"✓ Added {len(jobs)} jobs")
        
        print("Mapping Skills to Jobs...")
        # Define which skills are needed for which jobs
        skill_job_mappings = [
            ("Digital Marketing", "Digital Marketing Executive", "Critical"),
            ("Social Media Marketing", "Digital Marketing Executive", "Important"),
            ("Social Media Marketing", "Social Media Manager", "Critical"),
            ("Digital Marketing", "Social Media Manager", "Important"),
            ("SEO (Search Engine Optimization)", "SEO Specialist", "Critical"),
            ("Digital Marketing", "SEO Specialist", "Important"),
            ("Python Programming", "Python Developer", "Critical"),
            ("Web Development (HTML/CSS/JS)", "Web Developer", "Critical"),
            ("Data Entry & Excel", "Data Entry Operator", "Critical"),
            ("WordPress Development", "WordPress Developer", "Critical"),
            ("Web Development (HTML/CSS/JS)", "WordPress Developer", "Important"),
            ("Graphic Design", "Graphic Designer", "Critical"),
            ("Video Editing", "Video Editor", "Critical"),
            ("UI/UX Design", "UI/UX Designer", "Critical"),
            ("Graphic Design", "UI/UX Designer", "Important"),
            ("Tally ERP", "Accountant", "Critical"),
            ("Customer Service", "Customer Service Representative", "Critical"),
            ("Sales & Negotiation", "Sales Executive", "Critical"),
            ("Content Writing", "Content Writer", "Critical"),
            ("E-commerce Management", "E-commerce Manager", "Critical"),
            ("Digital Marketing", "E-commerce Manager", "Important"),
        ]
        
        for skill_name, job_title, importance in skill_job_mappings:
            skill = db.query(Skill).filter(Skill.name == skill_name).first()
            job = db.query(Job).filter(Job.title == job_title).first()
            if skill and job:
                mapping = JobSkillMapping(
                    skill_id=skill.id,
                    job_id=job.id,
                    importance=importance
                )
                db.add(mapping)
        db.commit()
        print(f"✓ Added skill-job mappings")
        
        print("Seeding Regions...")
        regions_data = [
            {"state": "Maharashtra", "district": "Mumbai", "population": 12442373, "urban_rural": "Urban"},
            {"state": "Maharashtra", "district": "Pune", "population": 5057709, "urban_rural": "Urban"},
            {"state": "Karnataka", "district": "Bengaluru", "population": 8443675, "urban_rural": "Urban"},
            {"state": "Delhi", "district": "New Delhi", "population": 16787941, "urban_rural": "Urban"},
            {"state": "Tamil Nadu", "district": "Chennai", "population": 7088000, "urban_rural": "Urban"},
            {"state": "Uttar Pradesh", "district": "Noida", "population": 637272, "urban_rural": "Semi-urban"},
            {"state": "Gujarat", "district": "Ahmedabad", "population": 5577940, "urban_rural": "Urban"},
            {"state": "West Bengal", "district": "Kolkata", "population": 4496694, "urban_rural": "Urban"},
            {"state": "Rajasthan", "district": "Jaipur", "population": 3046163, "urban_rural": "Urban"},
            {"state": "Telangana", "district": "Hyderabad", "population": 6809970, "urban_rural": "Urban"},
        ]
        
        regions = []
        for region_data in regions_data:
            region = Region(**region_data)
            db.add(region)
            regions.append(region)
        db.commit()
        print(f"✓ Added {len(regions)} regions")
        
        print("Seeding Regional Job Demand...")
        # Create demand for each region-job combination
        for region in regions:
            # Select random jobs with varying demand
            sampled_jobs = random.sample(jobs, min(10, len(jobs)))
            for job in sampled_jobs:
                demand = RegionalJobDemand(
                    region_id=region.id,
                    job_id=job.id,
                    demand_score=random.uniform(40, 95),
                    openings_count=random.randint(10, 200),
                    growth_trend=random.choice(["Growing", "Stable", "Growing", "Growing"])  # Bias towards growing
                )
                db.add(demand)
        db.commit()
        print(f"✓ Added regional job demand data")
        
        print("Seeding Learning Resources...")
        # Add learning resources for each skill
        resource_platforms = ["YouTube", "Coursera", "NPTEL", "Great Learning", "Udemy", "FreeCodeCamp"]
        
        for skill in skills:
            # Add 2-3 resources per skill
            for i in range(random.randint(2, 3)):
                resource = LearningResource(
                    skill_id=skill.id,
                    title=f"Complete {skill.name} Course",
                    url=f"https://example.com/{skill.name.lower().replace(' ', '-')}-{i+1}",
                    platform=random.choice(resource_platforms),
                    duration_hours=random.randint(10, 50),
                    cost="Free",
                    language=random.choice(["en", "hi", "en"]),  # Bias towards English
                    difficulty=skill.difficulty_level
                )
                db.add(resource)
        db.commit()
        print(f"✓ Added learning resources")
        
        print("\n✅ Database seeding completed successfully!")
        print(f"   - {len(skills)} skills")
        print(f"   - {len(jobs)} jobs")
        print(f"   - {len(regions)} regions")
        print(f"   - Regional demand data populated")
        print(f"   - Learning resources added")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
