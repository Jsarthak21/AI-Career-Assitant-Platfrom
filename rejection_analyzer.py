"""
Rejection Analysis & Learning System
Analyzes rejection patterns and provides actionable insights
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from collections import Counter
from config import Config

class RejectionAnalyzer:
    def __init__(self):
        """Initialize rejection analyzer with AI model"""
        api_key = Config.GEMINI_API_KEY
        
        if not api_key or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        print(f"✅ Rejection Analyzer initialized with {Config.GEMINI_MODEL}")
    
    def analyze_rejections(self, rejection_data):
        """
        Analyze patterns in job rejections
        
        Args:
            rejection_data: list of dicts with:
                - company_name
                - role
                - rejection_stage (application/phone/technical/final)
                - rejection_date
                - feedback (if any)
                - your_notes
        
        Returns:
            dict with comprehensive analysis
        """
        if not rejection_data:
            return {"error": "No rejection data provided"}
        
        # Calculate basic statistics
        total_rejections = len(rejection_data)
        stage_counts = Counter([r.get('rejection_stage', 'unknown') for r in rejection_data])
        role_counts = Counter([r.get('role', 'unknown') for r in rejection_data])
        
        # Prepare data for AI analysis
        rejection_summary = {
            "total_rejections": total_rejections,
            "rejection_by_stage": dict(stage_counts),
            "rejection_by_role": dict(role_counts),
            "recent_rejections": rejection_data[-5:] if len(rejection_data) > 5 else rejection_data
        }
        
        if not self.model:
            return self._get_fallback_analysis(rejection_summary)
        
        prompt = f"""
        As a career coach AI, analyze these job rejection patterns and provide actionable insights:
        
        Total Rejections: {total_rejections}
        Rejections by Stage: {json.dumps(dict(stage_counts), indent=2)}
        Rejections by Role Type: {json.dumps(dict(role_counts), indent=2)}
        
        Recent Rejections:
        {json.dumps(rejection_data[-10:], indent=2)}
        
        Provide analysis in JSON format with:
        
        1. pattern_analysis:
           - primary_weakness: Main area causing rejections
           - rejection_stage_insights: What each stage rejection means
           - role_mismatch_analysis: Are you applying to wrong roles?
           - timing_patterns: Any time-based patterns
        
        2. specific_recommendations: Array of 5-7 actionable steps with:
           - recommendation
           - priority (High/Medium/Low)
           - expected_impact
           - implementation_time
           - specific_actions
        
        3. skill_gaps: Identified skill deficiencies
        
        4. application_quality_score: 0-100 score with explanation
        
        5. interview_performance_score: 0-100 score with explanation
        
        6. resume_issues: Potential resume problems
        
        7. positive_indicators: What you're doing right
        
        8. success_probability: Predicted success rate if recommendations followed
        
        9. next_steps: Immediate actions for next 30 days
        
        10. mindset_advice: Psychological support and motivation
        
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
            result['total_rejections_analyzed'] = total_rejections
            result['statistics'] = rejection_summary
            
            return result
            
        except Exception as e:
            print(f"Error analyzing rejections: {e}")
            return self._get_fallback_analysis(rejection_summary)
    
    def get_stage_specific_advice(self, rejection_stage):
        """
        Get specific advice for rejection at particular stage
        
        Args:
            rejection_stage: application/phone/technical/final
        
        Returns:
            dict with stage-specific advice
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Provide detailed advice for candidates rejected at the {rejection_stage} stage.
        
        Return JSON with:
        1. common_reasons: Why rejections happen at this stage
        2. what_to_improve: Specific areas to work on
        3. preparation_tips: How to prepare better
        4. red_flags: What to avoid
        5. success_strategies: Proven strategies for this stage
        6. resources: Helpful resources and tools
        7. timeline: How long to prepare before next attempt
        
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
            print(f"Error getting stage advice: {e}")
            return {"error": str(e)}
    
    def predict_rejection_risk(self, application_data):
        """
        Predict likelihood of rejection for a new application
        
        Args:
            application_data: dict with:
                - role
                - company
                - your_experience
                - required_experience
                - skill_match_percentage
                - application_quality
        
        Returns:
            dict with risk assessment
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Assess rejection risk for this job application:
        
        Role: {application_data.get('role')}
        Company: {application_data.get('company')}
        Your Experience: {application_data.get('your_experience')} years
        Required Experience: {application_data.get('required_experience')} years
        Skill Match: {application_data.get('skill_match_percentage')}%
        Application Quality: {application_data.get('application_quality')}/10
        
        Return JSON with:
        1. rejection_risk: Low/Medium/High
        2. risk_percentage: 0-100
        3. risk_factors: Array of factors increasing risk
        4. mitigation_strategies: How to reduce risk
        5. application_stage_predictions:
           - application_screen_pass_probability
           - phone_screen_pass_probability
           - technical_pass_probability
           - final_pass_probability
        6. recommendation: Should you apply? Yes/No/Maybe
        7. improvements_needed: What to improve before applying
        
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
            print(f"Error predicting rejection risk: {e}")
            return {"error": str(e)}
    
    def generate_improvement_plan(self, analysis_results):
        """
        Generate personalized 90-day improvement plan
        
        Args:
            analysis_results: Results from analyze_rejections
        
        Returns:
            dict with detailed improvement plan
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Based on this rejection analysis, create a detailed 90-day improvement plan:
        
        {json.dumps(analysis_results, indent=2)}
        
        Return JSON with:
        1. week_by_week_plan: Array of 12 weeks with:
           - week_number
           - focus_area
           - specific_tasks
           - expected_outcomes
           - time_commitment
        
        2. skill_development: Skills to learn with timeline
        
        3. practice_schedule: Interview practice frequency
        
        4. application_strategy: How many and which types of jobs
        
        5. networking_goals: Networking activities
        
        6. milestones: Key checkpoints to measure progress
        
        7. success_metrics: How to measure improvement
        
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
            print(f"Error generating improvement plan: {e}")
            return {"error": str(e)}
    
    def _get_fallback_analysis(self, stats):
        """Fallback analysis when AI unavailable"""
        return {
            "pattern_analysis": {
                "primary_weakness": "Need more data for accurate analysis",
                "rejection_stage_insights": "Most rejections at application stage suggest resume improvements needed",
                "role_mismatch_analysis": "Consider targeting roles matching your experience level",
                "timing_patterns": "No clear timing patterns detected"
            },
            "specific_recommendations": [
                {
                    "recommendation": "Improve resume ATS compatibility",
                    "priority": "High",
                    "expected_impact": "30-40% increase in callbacks",
                    "implementation_time": "1 week",
                    "specific_actions": ["Use resume analyzer", "Add keywords", "Simplify formatting"]
                },
                {
                    "recommendation": "Practice technical interviews",
                    "priority": "High",
                    "expected_impact": "25-35% better performance",
                    "implementation_time": "2-4 weeks",
                    "specific_actions": ["Use interview coach", "Solve coding problems", "Mock interviews"]
                }
            ],
            "skill_gaps": ["Technical interview skills", "Resume optimization"],
            "application_quality_score": 65,
            "interview_performance_score": 60,
            "resume_issues": ["May need better keyword optimization", "Consider quantifying achievements"],
            "positive_indicators": ["Consistent application efforts", "Diverse role targeting"],
            "success_probability": "75% with recommended improvements",
            "next_steps": ["Revise resume", "Practice interviews", "Target 5-10 applications per week"],
            "mindset_advice": "Rejections are learning opportunities. Each one brings you closer to success.",
            "analysis_date": datetime.now().isoformat(),
            "total_rejections_analyzed": stats.get('total_rejections', 0),
            "statistics": stats
        }

# Example usage
if __name__ == "__main__":
    analyzer = RejectionAnalyzer()
    
    # Sample rejection data
    rejections = [
        {
            "company_name": "Tech Corp",
            "role": "Software Engineer",
            "rejection_stage": "application",
            "rejection_date": "2024-01-15",
            "feedback": None,
            "your_notes": "Applied online"
        },
        {
            "company_name": "StartupXYZ",
            "role": "Full Stack Developer",
            "rejection_stage": "phone",
            "rejection_date": "2024-01-20",
            "feedback": "Looking for more experience",
            "your_notes": "Phone screen went okay"
        },
        {
            "company_name": "Big Tech",
            "role": "Senior Developer",
            "rejection_stage": "technical",
            "rejection_date": "2024-01-25",
            "feedback": None,
            "your_notes": "Struggled with system design"
        }
    ]
    
    analysis = analyzer.analyze_rejections(rejections)
    print(json.dumps(analysis, indent=2))
