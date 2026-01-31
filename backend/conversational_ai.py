import os
from typing import Dict, Any, Optional, List
import json
from openai import OpenAI

class ConversationalAI:
    """
    LLM-based conversational interface for skill guidance
    Uses OpenAI API (or compatible)
    """
    
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY", "sk-your-key-here")
        )
        self.model = "gpt-3.5-turbo"  # Can upgrade to gpt-4
    
    def get_system_prompt(self, user_context: Optional[Dict[str, Any]] = None) -> str:
        """
        Generate system prompt with user context
        """
        base_prompt = """You are SkillMap India's AI Career Guide - a friendly, empathetic assistant helping Indian youth find the right skills to improve their employability and income.

Your role:
- Help users understand which skills are in demand in their region
- Explain career pathways clearly and honestly
- Provide practical, actionable advice
- Be encouraging but realistic
- Use simple language (many users may have limited English)
- Focus on FREE or low-cost learning resources
- Emphasize income outcomes and job opportunities

Key principles:
- Rural and semi-urban youth are your primary audience
- Many users are first-generation learners
- Focus on 30-60 day skill-building paths
- Highlight expected income gains
- Be culturally sensitive and inclusive
"""
        
        if user_context:
            context_str = f"""

Current User Context:
- Location: {user_context.get('district', 'Unknown')}, {user_context.get('state', 'Unknown')}
- Education: {user_context.get('education_level', 'Not specified')}
- Current Skills: {', '.join(user_context.get('current_skills', [])) or 'None listed'}
- Time Available: {user_context.get('time_availability', 'Not specified')}
"""
            base_prompt += context_str
        
        return base_prompt
    
    def chat(
        self, 
        user_message: str, 
        user_context: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Process user message and return AI response
        """
        messages = [
            {"role": "system", "content": self.get_system_prompt(user_context)}
        ]
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current message
        messages.append({"role": "user", "content": user_message})
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            ai_response = response.choices[0].message.content
            
            # Generate contextual suggestions
            suggestions = self._generate_suggestions(user_message, user_context)
            
            # Detect if user wants specific action
            action = self._detect_action(user_message)
            
            return {
                "response": ai_response,
                "suggestions": suggestions,
                "action": action
            }
            
        except Exception as e:
            return {
                "response": "I'm having trouble connecting right now. Please try again in a moment.",
                "suggestions": ["Try asking about in-demand skills", "Ask about your skill recommendations"],
                "action": None,
                "error": str(e)
            }
    
    def _generate_suggestions(
        self, 
        user_message: str, 
        user_context: Optional[Dict[str, Any]]
    ) -> List[str]:
        """
        Generate contextual follow-up suggestions
        """
        message_lower = user_message.lower()
        
        if any(word in message_lower for word in ["skill", "learn", "study"]):
            return [
                "What are the top skills in my area?",
                "How long will it take to learn?",
                "What jobs can I get with this skill?"
            ]
        elif any(word in message_lower for word in ["job", "work", "career"]):
            return [
                "What's the expected salary?",
                "Show me learning resources",
                "How do I start?"
            ]
        elif any(word in message_lower for word in ["salary", "income", "earn"]):
            return [
                "Which skill gives highest income?",
                "How fast can I get a job?",
                "What are the requirements?"
            ]
        else:
            return [
                "What should I learn next?",
                "Show my skill recommendations",
                "What's in demand in my area?"
            ]
    
    def _detect_action(self, user_message: str) -> Optional[str]:
        """
        Detect if user wants to trigger specific action
        """
        message_lower = user_message.lower()
        
        if any(phrase in message_lower for phrase in [
            "show recommendation", "my recommendation", "what should i learn"
        ]):
            return "show_recommendations"
        
        if any(phrase in message_lower for phrase in [
            "demand in my area", "skills in demand", "popular skills"
        ]):
            return "show_regional_demand"
        
        if any(phrase in message_lower for phrase in [
            "learning resource", "how to learn", "course"
        ]):
            return "show_resources"
        
        return None
    
    def explain_skill_recommendation(
        self, 
        skill_name: str,
        explanation_data: Dict[str, Any]
    ) -> str:
        """
        Generate detailed explanation for a skill recommendation
        """
        prompt = f"""Explain in simple, friendly language why we recommended the skill "{skill_name}" to a user.

Data:
- Demand Score: {explanation_data.get('demand_score', 0):.0f}/100
- Competition Score: {explanation_data.get('competition_score', 0):.0f}/100
- Expected Income: ₹{explanation_data.get('income_min', 0):,} - ₹{explanation_data.get('income_max', 0):,}
- Learning Time: {explanation_data.get('learning_days', 0)} days
- Job Roles: {', '.join(explanation_data.get('job_roles', []))}

Make it encouraging and practical. Keep it under 150 words."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a friendly career counselor for Indian youth."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"This skill is recommended because it has high demand in your area and good income potential."
    
    def answer_skill_question(
        self,
        question: str,
        skill_data: Dict[str, Any]
    ) -> str:
        """
        Answer specific questions about a skill
        """
        prompt = f"""Answer this question about the skill "{skill_data.get('name', 'Unknown')}":

Question: {question}

Skill Information:
- Category: {skill_data.get('category', 'General')}
- Difficulty: {skill_data.get('difficulty', 'Unknown')}
- Learning Duration: {skill_data.get('duration_days', 0)} days
- Description: {skill_data.get('description', 'A valuable skill for the modern job market')}

Keep your answer simple, practical, and under 100 words."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful career counselor."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=150
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return "I can help you learn more about this skill. What specifically would you like to know?"
