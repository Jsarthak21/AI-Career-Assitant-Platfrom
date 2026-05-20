"""
AI-Powered Career Path Predictor
Predicts career trajectory and provides personalized roadmap
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from config import Config

class CareerPredictor:
    def __init__(self):
        """Initialize the career predictor with AI model"""
        api_key = Config.GEMINI_API_KEY
        
        if not api_key or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        print(f"✅ Career Predictor initialized with {Config.GEMINI_MODEL}")
    
    def predict_career_path(self, user_data):
        """
        Predict career path based on user's current profile
        
        Args:
            user_data: dict with keys:
                - current_role: str
                - skills: list
                - experience_years: int
                - education: str
                - industry: str
                - goals: str
        
        Returns:
            dict with predictions and recommendations
        """
        if not self.model:
            return self._get_fallback_prediction()
        
        prompt = f"""
        As a career advisor AI, analyze this professional profile and provide a detailed career path prediction:
        
        Current Role: {user_data.get('current_role', 'Not specified')}
        Skills: {', '.join(user_data.get('skills', []))}
        Experience: {user_data.get('experience_years', 0)} years
        Education: {user_data.get('education', 'Not specified')}
        Industry: {user_data.get('industry', 'Technology')}
        Career Goals: {user_data.get('goals', 'Career growth')}
        
        Provide a comprehensive analysis in JSON format with:
        1. predicted_roles: Array of 3-5 potential roles in 1, 3, and 5 years with:
           - role_title
           - timeline (1 year, 3 years, 5 years)
           - probability (0-100)
           - required_skills
           - salary_range
        
        2. salary_growth: Object with:
           - current_estimate
           - year_1_estimate
           - year_3_estimate
           - year_5_estimate
           - growth_percentage
        
        3. skill_recommendations: Array of skills to learn with:
           - skill_name
           - priority (High/Medium/Low)
           - impact_on_salary (percentage increase)
           - learning_time (months)
           - reason
        
        4. alternative_paths: Array of 2-3 alternative career directions
        
        5. market_insights: Current market trends affecting this career
        
        6. action_plan: Step-by-step 90-day action plan
        
        Return ONLY valid JSON, no markdown formatting.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Clean markdown formatting if present
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            result['generated_at'] = datetime.now().isoformat()
            result['confidence'] = 85  # AI confidence score
            
            return result
            
        except Exception as e:
            print(f"Error in career prediction: {e}")
            return self._get_fallback_prediction()
    
    def analyze_skill_impact(self, current_skills, target_role):
        """
        Analyze impact of learning new skills for target role
        
        Args:
            current_skills: list of current skills
            target_role: desired role
        
        Returns:
            dict with skill gap analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Analyze the skill gap for this career transition:
        
        Current Skills: {', '.join(current_skills)}
        Target Role: {target_role}
        
        Provide analysis in JSON format with:
        1. missing_skills: Array of skills needed with priority
        2. transferable_skills: Skills that apply to new role
        3. learning_path: Ordered sequence of skills to learn
        4. estimated_timeline: Total months to become job-ready
        5. salary_impact: Expected salary increase percentage
        6. difficulty_level: Easy/Medium/Hard
        7. recommendations: Specific courses or resources
        
        Return ONLY valid JSON.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            return json.loads(result_text.strip())
            
        except Exception as e:
            print(f"Error in skill impact analysis: {e}")
            return {"error": str(e)}
    
    def get_market_demand(self, skills):
        """
        Get current market demand for skills
        
        Args:
            skills: list of skills
        
        Returns:
            dict with demand analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Analyze current market demand for these skills:
        {', '.join(skills)}
        
        Provide analysis in JSON format with:
        1. skill_demand: Array with each skill's:
           - skill_name
           - demand_level (High/Medium/Low)
           - average_salary
           - job_openings_trend
           - future_outlook
        
        2. skill_combinations: Valuable skill combinations
        3. emerging_trends: Related emerging technologies
        4. geographic_hotspots: Best locations for these skills
        
        Return ONLY valid JSON.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            return json.loads(result_text.strip())
            
        except Exception as e:
            print(f"Error in market demand analysis: {e}")
            return {"error": str(e)}
    
    def _get_fallback_prediction(self):
        """Fallback prediction when AI is unavailable"""
        return {
            "predicted_roles": [
                {
                    "role_title": "Senior Software Engineer",
                    "timeline": "1 year",
                    "probability": 75,
                    "required_skills": ["Advanced Python", "System Design", "Leadership"],
                    "salary_range": "$100,000 - $130,000"
                },
                {
                    "role_title": "Tech Lead",
                    "timeline": "3 years",
                    "probability": 65,
                    "required_skills": ["Team Management", "Architecture", "Mentoring"],
                    "salary_range": "$130,000 - $160,000"
                },
                {
                    "role_title": "Engineering Manager",
                    "timeline": "5 years",
                    "probability": 55,
                    "required_skills": ["People Management", "Strategy", "Budgeting"],
                    "salary_range": "$150,000 - $200,000"
                }
            ],
            "salary_growth": {
                "current_estimate": "$80,000",
                "year_1_estimate": "$95,000",
                "year_3_estimate": "$125,000",
                "year_5_estimate": "$160,000",
                "growth_percentage": "100%"
            },
            "skill_recommendations": [
                {
                    "skill_name": "System Design",
                    "priority": "High",
                    "impact_on_salary": "15-20%",
                    "learning_time": "3-6 months",
                    "reason": "Critical for senior roles"
                },
                {
                    "skill_name": "Cloud Architecture (AWS/Azure)",
                    "priority": "High",
                    "impact_on_salary": "10-15%",
                    "learning_time": "4-6 months",
                    "reason": "High market demand"
                }
            ],
            "alternative_paths": [
                "Technical Architect",
                "Product Manager (Technical)",
                "DevOps Lead"
            ],
            "market_insights": "Strong demand for experienced developers with cloud and system design skills.",
            "action_plan": "Focus on system design and leadership skills in next 90 days.",
            "generated_at": datetime.now().isoformat(),
            "confidence": 70
        }

# Example usage
if __name__ == "__main__":
    predictor = CareerPredictor()
    
    user_profile = {
        "current_role": "Software Developer",
        "skills": ["Python", "JavaScript", "React", "Node.js", "SQL"],
        "experience_years": 3,
        "education": "Bachelor's in Computer Science",
        "industry": "Technology",
        "goals": "Become a Tech Lead in 3 years"
    }
    
    prediction = predictor.predict_career_path(user_profile)
    print(json.dumps(prediction, indent=2))
