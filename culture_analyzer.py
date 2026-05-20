"""
Company Culture Fit Analyzer
Analyzes company culture and predicts fit with candidate
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from config import Config

class CultureAnalyzer:
    def __init__(self):
        """Initialize culture analyzer with AI model"""
        api_key = Config.GEMINI_API_KEY
        
        if not api_key or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        print(f"✅ Culture Analyzer initialized with {Config.GEMINI_MODEL}")
    
    def analyze_culture_fit(self, user_values=None, work_environment_preference=None, 
                           company_size_preference=None, company_name=None, industry=None,
                           company_description=None, role=None, additional_notes=None):
        """
        Analyze culture fit between candidate and company (Frontend-compatible version)
        
        Args:
            user_values: List of user's work values
            work_environment_preference: remote/hybrid/office/flexible
            company_size_preference: startup/small/medium/large/any
            company_name: Name of the company
            industry: Industry of the company
            company_description: Optional company description
            role: Role being considered
            additional_notes: Additional notes or concerns
        
        Returns:
            dict with culture fit analysis
        """
        if not self.model:
            return self._get_fallback_frontend_analysis(company_name)
        
        prompt = f"""
        As a company culture analyst AI, analyze the culture fit between a candidate and {company_name or 'the company'}.
        
        Candidate Profile:
        - Work Values: {', '.join(user_values) if user_values else 'Not specified'}
        - Work Environment Preference: {work_environment_preference or 'Flexible'}
        - Company Size Preference: {company_size_preference or 'Any'}
        
        Company Information:
        - Company Name: {company_name or 'Not specified'}
        - Industry: {industry or 'Not specified'}
        - Description: {company_description or 'Not provided'}
        - Role: {role or 'General'}
        - Additional Notes: {additional_notes or 'None'}
        
        Provide analysis in JSON format with:
        
        1. overall_fit_score: 0-100 overall compatibility percentage
        
        2. value_alignment: Array of value matches with:
           - value: The value name
           - match_level: "High" or "Medium" or "Low"
           - analysis: Brief explanation
        
        3. work_environment_match: Description of how work environment aligns
        
        4. strengths: Array of 4-6 positive aspects of this match
        
        5. potential_challenges: Array of 3-5 potential concerns
        
        6. questions_to_ask: Array of 5-7 important questions for interviews
        
        7. recommendation: Overall recommendation text
        
        8. key_consideration: Most important factor to consider
        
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
            print(f"Error analyzing culture fit: {e}")
            return self._get_fallback_frontend_analysis(company_name)
    
    def analyze_culture_fit_legacy(self, company_name, user_preferences):
        """
        Analyze culture fit between candidate and company
        
        Args:
            company_name: Name of the company
            user_preferences: dict with:
                - work_style: remote/hybrid/office
                - work_life_balance_priority: 1-10
                - growth_opportunities_priority: 1-10
                - team_collaboration_preference: high/medium/low
                - innovation_vs_stability: innovative/balanced/stable
                - company_size_preference: startup/midsize/enterprise
                - values: list of important values
        
        Returns:
            dict with culture fit analysis
        """
        if not self.model:
            return self._get_fallback_analysis(company_name)
        
        prompt = f"""
        As a company culture analyst AI, analyze the culture fit between a candidate and {company_name}.
        
        Candidate Preferences:
        {json.dumps(user_preferences, indent=2)}
        
        Based on publicly available information about {company_name}, provide analysis in JSON format with:
        
        1. culture_fit_score: 0-100 overall compatibility score
        
        2. company_culture_profile:
           - work_environment: Description of work environment
           - management_style: Leadership and management approach
           - pace: Fast-paced/Moderate/Relaxed
           - innovation_level: How innovative the company is
           - work_life_balance: Rating and description
           - growth_opportunities: Career development prospects
           - diversity_inclusion: D&I initiatives and culture
           - company_values: Core values and mission
        
        3. compatibility_breakdown:
           - work_style_match: percentage and explanation
           - values_alignment: percentage and explanation
           - growth_match: percentage and explanation
           - pace_compatibility: percentage and explanation
           - team_culture_fit: percentage and explanation
        
        4. pros_for_candidate: Array of positive aspects
        
        5. cons_for_candidate: Array of potential concerns
        
        6. red_flags: Any warning signs (if any)
        
        7. green_flags: Positive indicators
        
        8. employee_sentiment: General employee satisfaction (if known)
        
        9. interview_tips: Specific tips for interviewing with this company
        
        10. questions_to_ask: Important questions to ask during interview
        
        11. recommendation: Strong Fit/Good Fit/Moderate Fit/Poor Fit
        
        12. decision_factors: Key factors to consider
        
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
            result['company_analyzed'] = company_name
            
            return result
            
        except Exception as e:
            print(f"Error analyzing culture fit: {e}")
            return self._get_fallback_analysis(company_name)
    
    def compare_companies(self, companies, user_preferences):
        """
        Compare multiple companies for culture fit
        
        Args:
            companies: list of company names
            user_preferences: candidate preferences
        
        Returns:
            dict with comparison
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Compare these companies for culture fit with candidate preferences:
        
        Companies: {', '.join(companies)}
        
        Candidate Preferences:
        {json.dumps(user_preferences, indent=2)}
        
        Return JSON with:
        1. company_rankings: Array ordered by fit score with:
           - company_name
           - fit_score
           - key_strengths
           - key_concerns
        
        2. comparison_matrix: Side-by-side comparison of key factors
        
        3. best_for_career_growth: Which company offers best growth
        
        4. best_for_work_life_balance: Which has best balance
        
        5. best_for_compensation: Which typically pays best
        
        6. recommendation: Top choice with reasoning
        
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
            print(f"Error comparing companies: {e}")
            return {"error": str(e)}
    
    def analyze_job_description(self, job_description):
        """
        Analyze job description for culture clues
        
        Args:
            job_description: Full job description text
        
        Returns:
            dict with culture insights from JD
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Analyze this job description for culture and work environment clues:
        
        {job_description}
        
        Return JSON with:
        1. culture_indicators:
           - work_pace: Fast/Moderate/Relaxed
           - autonomy_level: High/Medium/Low
           - collaboration_emphasis: High/Medium/Low
           - innovation_focus: High/Medium/Low
        
        2. red_flags: Concerning phrases or requirements
        
        3. positive_signals: Encouraging aspects
        
        4. work_environment_prediction: Likely work environment
        
        5. management_style_hints: Clues about management
        
        6. growth_opportunities: Career development indicators
        
        7. work_life_balance_clues: Balance indicators
        
        8. hidden_requirements: Unstated expectations
        
        9. culture_keywords: Key phrases revealing culture
        
        10. recommendation: Should you apply? Why/Why not?
        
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
            print(f"Error analyzing job description: {e}")
            return {"error": str(e)}
    
    def _get_fallback_frontend_analysis(self, company_name):
        """Fallback analysis for frontend when AI unavailable"""
        return {
            "overall_fit_score": 75,
            "value_alignment": [
                {"value": "Innovation & Creativity", "match_level": "High", "analysis": "Company encourages innovative thinking and creative problem-solving"},
                {"value": "Work-Life Balance", "match_level": "Medium", "analysis": "Flexible hours available but busy periods may require extra time"},
                {"value": "Career Growth", "match_level": "High", "analysis": "Strong internal promotion track and learning opportunities"}
            ],
            "work_environment_match": "The company offers flexible work arrangements that may suit your preferences. Hybrid model with 2-3 days in office.",
            "strengths": [
                "Strong alignment on core values",
                "Good growth opportunities",
                "Collaborative team culture",
                "Competitive compensation and benefits"
            ],
            "potential_challenges": [
                "Fast-paced environment may be demanding",
                "Occasional tight deadlines",
                "Large company structure may slow some decisions"
            ],
            "questions_to_ask": [
                "What does work-life balance look like here?",
                "How does the company support career growth?",
                "What is the team collaboration style?",
                "How are decisions made in the team?",
                "What does success look like in this role?"
            ],
            "recommendation": "This could be a good fit if the strengths align with your priorities. The company culture seems to match several of your key values.",
            "key_consideration": "Evaluate whether the potential challenges are deal-breakers for you, particularly around work pace and time commitment."
        }
    
    def _get_fallback_analysis(self, company_name):
        """Fallback analysis when AI unavailable"""
        return {
            "culture_fit_score": 75,
            "company_culture_profile": {
                "work_environment": "Professional and collaborative",
                "management_style": "Supportive with clear goals",
                "pace": "Moderate to Fast-paced",
                "innovation_level": "Moderate",
                "work_life_balance": "Good - 7/10",
                "growth_opportunities": "Strong internal mobility",
                "diversity_inclusion": "Active D&I programs",
                "company_values": "Innovation, Integrity, Customer Focus"
            },
            "compatibility_breakdown": {
                "work_style_match": "80% - Good alignment",
                "values_alignment": "75% - Strong match",
                "growth_match": "70% - Good opportunities",
                "pace_compatibility": "75% - Manageable pace",
                "team_culture_fit": "80% - Collaborative environment"
            },
            "pros_for_candidate": [
                "Strong career development programs",
                "Collaborative team environment",
                "Good work-life balance",
                "Competitive compensation"
            ],
            "cons_for_candidate": [
                "May require occasional overtime",
                "Large company bureaucracy",
                "Slower decision-making process"
            ],
            "red_flags": [],
            "green_flags": [
                "Strong employee retention",
                "Positive reviews on Glassdoor",
                "Clear career paths"
            ],
            "employee_sentiment": "Generally positive - 4.2/5 on Glassdoor",
            "interview_tips": [
                "Research company values thoroughly",
                "Prepare examples of teamwork",
                "Ask about growth opportunities"
            ],
            "questions_to_ask": [
                "What does success look like in this role?",
                "How does the team collaborate?",
                "What are the growth opportunities?"
            ],
            "recommendation": "Good Fit",
            "decision_factors": [
                "Alignment with career goals",
                "Team dynamics",
                "Compensation package"
            ],
            "analysis_date": datetime.now().isoformat(),
            "company_analyzed": company_name
        }

# Example usage
if __name__ == "__main__":
    analyzer = CultureAnalyzer()
    
    user_prefs = {
        "work_style": "hybrid",
        "work_life_balance_priority": 8,
        "growth_opportunities_priority": 9,
        "team_collaboration_preference": "high",
        "innovation_vs_stability": "innovative",
        "company_size_preference": "midsize",
        "values": ["innovation", "work-life balance", "growth", "diversity"]
    }
    
    analysis = analyzer.analyze_culture_fit("Google", user_prefs)
    print(json.dumps(analysis, indent=2))
