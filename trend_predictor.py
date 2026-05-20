"""
Industry Trend Predictor
Predicts which skills will be in demand 1-3 years from now
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from config import Config

class TrendPredictor:
    def __init__(self):
        """Initialize trend predictor with AI model"""
        api_key = Config.GEMINI_API_KEY
        
        if not api_key or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        print(f"✅ Trend Predictor initialized with {Config.GEMINI_MODEL}")
    
    def analyze_industry_trends(self, industry="Technology", role=None, experience_level="mid", region="global"):
        """
        Comprehensive industry trends analysis for the frontend
        
        Args:
            industry: Industry to analyze
            role: Specific role (optional)
            experience_level: entry/mid/senior/lead
            region: global/north_america/europe/asia/other
        
        Returns:
            dict with comprehensive analysis
        """
        if not self.model:
            return self._get_fallback_industry_analysis()
        
        prompt = f"""
        Provide comprehensive industry trends analysis for:
        - Industry: {industry}
        - Role: {role or 'General'}
        - Experience Level: {experience_level}
        - Region: {region}
        
        Return JSON with:
        
        1. market_overview:
           - industry_health: Brief description
           - growth_rate: Expected growth percentage
           - key_drivers: What's driving the industry
        
        2. hot_skills: Array of 8-10 most in-demand skills (just skill names)
        
        3. job_market_trends: Array of 5-7 trends with:
           - trend: Description
           - direction: "up" or "down" or "stable"
           - impact: Brief impact description
        
        4. salary_trends:
           - average_range: Salary range string
           - yoy_change: Year-over-year change description
           - top_paying: Top paying specializations
        
        5. emerging_opportunities: Array of 4-6 opportunity descriptions
        
        6. declining_areas: Array of 3-5 declining area descriptions
        
        7. recommendations: Array of 5-7 actionable recommendations
        
        Return ONLY valid JSON, no markdown.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Clean markdown
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return result
            
        except Exception as e:
            print(f"Error analyzing industry trends: {e}")
            return self._get_fallback_industry_analysis()
    
    def predict_skill_trends(self, industry="Technology", time_horizon="3 years"):
        """
        Predict skill trends for specified industry and timeframe
        
        Args:
            industry: Industry to analyze
            time_horizon: "1 year", "2 years", or "3 years"
        
        Returns:
            dict with trend predictions
        """
        if not self.model:
            return self._get_fallback_trends()
        
        prompt = f"""
        As an industry analyst AI, predict technology and skill trends for the {industry} industry 
        over the next {time_horizon}.
        
        Provide comprehensive analysis in JSON format with:
        
        1. emerging_skills: Array of 10-15 skills that will be in high demand with:
           - skill_name
           - current_demand_level (Low/Medium/High)
           - predicted_growth_percentage
           - time_to_peak (months)
           - related_technologies
           - average_salary_range
           - learning_difficulty (Easy/Medium/Hard)
           - why_trending (brief explanation)
        
        2. declining_skills: Array of 5-8 skills losing relevance with:
           - skill_name
           - decline_rate
           - replacement_skills
           - transition_advice
        
        3. skill_combinations: Array of powerful skill combinations with:
           - combination_name
           - skills_included
           - market_value
           - job_roles
        
        4. industry_shifts: Major changes affecting the industry
        
        5. geographic_trends: Where these skills are most valued
        
        6. salary_predictions: Expected salary ranges for key roles
        
        7. early_mover_advantages: Skills to learn NOW for future advantage
        
        8. automation_impact: Which roles/skills will be automated
        
        Return ONLY valid JSON, no markdown.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Clean markdown
            if result_text.startswith('```json'):
                result_text = result_text[7:]
            if result_text.startswith('```'):
                result_text = result_text[3:]
            if result_text.endswith('```'):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            result['analysis_date'] = datetime.now().isoformat()
            result['industry'] = industry
            result['time_horizon'] = time_horizon
            
            return result
            
        except Exception as e:
            print(f"Error predicting trends: {e}")
            return self._get_fallback_trends()
    
    def analyze_skill_future(self, skill_name):
        """
        Analyze future prospects of a specific skill
        
        Args:
            skill_name: Name of the skill to analyze
        
        Returns:
            dict with detailed skill analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Provide detailed future analysis for the skill: {skill_name}
        
        Return JSON with:
        1. current_status:
           - demand_level
           - average_salary
           - job_openings
           - competition_level
        
        2. future_outlook:
           - 1_year_prediction
           - 3_year_prediction
           - 5_year_prediction
           - growth_trajectory (Growing/Stable/Declining)
        
        3. related_skills: Complementary skills to learn
        
        4. career_paths: Roles that use this skill
        
        5. learning_resources: Where to learn this skill
        
        6. market_saturation: Is the market oversaturated?
        
        7. automation_risk: Will AI/automation replace this?
        
        8. recommendation: Should someone learn this skill now?
        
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
            print(f"Error analyzing skill future: {e}")
            return {"error": str(e)}
    
    def get_emerging_technologies(self):
        """
        Get list of emerging technologies to watch
        
        Returns:
            dict with emerging tech analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = """
        List and analyze the top 15 emerging technologies that professionals should watch.
        
        Return JSON with:
        1. technologies: Array with:
           - tech_name
           - maturity_level (Emerging/Growing/Mainstream)
           - adoption_timeline
           - key_skills_needed
           - potential_impact (High/Medium/Low)
           - industries_affected
           - learning_curve
           - job_opportunities
        
        2. breakthrough_predictions: Technologies likely to breakthrough soon
        
        3. investment_trends: Where companies are investing
        
        4. skill_preparation: How to prepare for these technologies
        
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
            print(f"Error getting emerging technologies: {e}")
            return {"error": str(e)}
    
    def compare_skills(self, skill1, skill2):
        """
        Compare two skills for career decision making
        
        Args:
            skill1: First skill name
            skill2: Second skill name
        
        Returns:
            dict with comparison
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Compare these two skills for career development:
        Skill A: {skill1}
        Skill B: {skill2}
        
        Return JSON with:
        1. comparison_matrix:
           - current_demand (which is higher)
           - future_growth (which has better prospects)
           - salary_potential (which pays more)
           - learning_difficulty (which is easier)
           - job_opportunities (which has more openings)
           - longevity (which will stay relevant longer)
        
        2. winner: Which skill is better overall
        
        3. recommendation: Detailed advice on which to learn
        
        4. ideal_scenario: When to learn both
        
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
            print(f"Error comparing skills: {e}")
            return {"error": str(e)}
    
    def _get_fallback_industry_analysis(self):
        """Fallback industry analysis when AI unavailable"""
        return {
            "market_overview": {
                "industry_health": "The industry is showing strong growth with increasing demand for skilled professionals.",
                "growth_rate": "Expected to grow 15-20% annually over the next 3 years.",
                "key_drivers": "Digital transformation, AI adoption, and remote work trends."
            },
            "hot_skills": ["Python", "Cloud Computing", "Machine Learning", "DevOps", "Cybersecurity", "React", "Docker", "Kubernetes"],
            "job_market_trends": [
                {"trend": "Remote work opportunities increasing", "direction": "up", "impact": "High demand for distributed team skills"},
                {"trend": "AI/ML roles growing rapidly", "direction": "up", "impact": "Strong salary growth in this area"},
                {"trend": "Traditional IT support roles declining", "direction": "down", "impact": "Automation replacing routine tasks"}
            ],
            "salary_trends": {
                "average_range": "$80,000 - $150,000 depending on experience and location",
                "yoy_change": "+8-12% increase for most roles",
                "top_paying": "AI/ML Engineers, Cloud Architects, Security Specialists"
            },
            "emerging_opportunities": [
                "AI and Machine Learning integration",
                "Cloud-native development",
                "Cybersecurity specialization",
                "Data engineering and analytics"
            ],
            "declining_areas": [
                "Manual testing roles",
                "On-premise infrastructure management",
                "Legacy system maintenance"
            ],
            "recommendations": [
                "Focus on learning cloud technologies (AWS, Azure, GCP)",
                "Develop AI/ML skills through online courses and projects",
                "Build a strong portfolio showcasing modern tech stack",
                "Network with professionals in emerging areas",
                "Consider certifications in high-demand technologies"
            ]
        }
    
    def _get_fallback_trends(self):
        """Fallback trends when AI unavailable"""
        return {
            "emerging_skills": [
                {
                    "skill_name": "Artificial Intelligence & Machine Learning",
                    "current_demand_level": "High",
                    "predicted_growth_percentage": "150%",
                    "time_to_peak": "18 months",
                    "related_technologies": ["Python", "TensorFlow", "PyTorch"],
                    "average_salary_range": "$120,000 - $180,000",
                    "learning_difficulty": "Hard",
                    "why_trending": "AI integration across all industries"
                },
                {
                    "skill_name": "Cloud Architecture (AWS/Azure/GCP)",
                    "current_demand_level": "High",
                    "predicted_growth_percentage": "120%",
                    "time_to_peak": "12 months",
                    "related_technologies": ["Docker", "Kubernetes", "Terraform"],
                    "average_salary_range": "$110,000 - $160,000",
                    "learning_difficulty": "Medium",
                    "why_trending": "Cloud migration acceleration"
                },
                {
                    "skill_name": "Cybersecurity",
                    "current_demand_level": "High",
                    "predicted_growth_percentage": "100%",
                    "time_to_peak": "24 months",
                    "related_technologies": ["Penetration Testing", "Security Auditing"],
                    "average_salary_range": "$100,000 - $150,000",
                    "learning_difficulty": "Hard",
                    "why_trending": "Increasing cyber threats"
                }
            ],
            "declining_skills": [
                {
                    "skill_name": "jQuery",
                    "decline_rate": "30% per year",
                    "replacement_skills": ["React", "Vue.js", "Angular"],
                    "transition_advice": "Learn modern JavaScript frameworks"
                }
            ],
            "skill_combinations": [
                {
                    "combination_name": "Full Stack + AI",
                    "skills_included": ["Python", "React", "Machine Learning", "APIs"],
                    "market_value": "Very High",
                    "job_roles": ["AI Engineer", "ML Engineer", "Full Stack AI Developer"]
                }
            ],
            "industry_shifts": "Rapid AI adoption, remote work normalization, cloud-first strategies",
            "geographic_trends": "San Francisco, Seattle, Austin, Remote opportunities growing",
            "salary_predictions": "AI/ML roles: $150K+, Cloud: $130K+, Cybersecurity: $120K+",
            "early_mover_advantages": ["Generative AI", "Edge Computing", "Quantum Computing basics"],
            "automation_impact": "Routine coding tasks being automated, focus shifting to architecture and problem-solving",
            "analysis_date": datetime.now().isoformat(),
            "industry": "Technology",
            "time_horizon": "3 years"
        }

# Example usage
if __name__ == "__main__":
    predictor = TrendPredictor()
    
    # Predict trends
    trends = predictor.predict_skill_trends("Technology", "3 years")
    print("=== SKILL TRENDS ===")
    print(json.dumps(trends, indent=2))
    
    # Analyze specific skill
    skill_analysis = predictor.analyze_skill_future("React")
    print("\n=== REACT ANALYSIS ===")
    print(json.dumps(skill_analysis, indent=2))
