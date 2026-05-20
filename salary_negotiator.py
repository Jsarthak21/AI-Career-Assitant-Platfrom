"""
AI-Powered Salary Negotiation Simulator
Interactive negotiation practice with realistic scenarios
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
import random
from config import Config

class SalaryNegotiator:
    def __init__(self):
        """Initialize salary negotiator with AI model"""
        api_key = Config.GEMINI_API_KEY
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
            print(f"✅ Salary Negotiator initialized with {Config.GEMINI_MODEL}")
        else:
            self.model = None
            print("⚠️  Salary Negotiator: No API key, using fallback mode")
        
        self.conversation_history = []
        self.current_scenario = None
    
    def start_negotiation(self, scenario_data):
        """
        Start a new negotiation scenario
        
        Args:
            scenario_data: dict with:
                - role: Job title
                - initial_offer: Initial salary offer
                - market_rate: Market average for role
                - your_experience: Years of experience
                - competing_offer: If you have another offer
                - benefits_priority: What matters most
        
        Returns:
            dict with scenario setup and first AI response
        """
        self.conversation_history = []
        self.current_scenario = scenario_data
        
        if not self.model:
            return self._get_fallback_start()
        
        prompt = f"""
        You are a hiring manager conducting salary negotiations. Be realistic, professional, and strategic.
        
        Scenario:
        - Role: {scenario_data.get('role')}
        - Initial Offer: ${scenario_data.get('initial_offer'):,}
        - Market Rate: ${scenario_data.get('market_rate'):,}
        - Candidate Experience: {scenario_data.get('your_experience')} years
        - Competing Offer: {scenario_data.get('competing_offer', 'None')}
        
        Start the negotiation by presenting the initial offer. Be friendly but firm.
        Keep response under 100 words.
        
        Return JSON with:
        {{
            "message": "Your opening statement",
            "current_offer": {scenario_data.get('initial_offer')},
            "tone": "friendly/neutral/firm",
            "negotiation_stage": "initial_offer"
        }}
        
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
            
            result = json.loads(result_text.strip())
            
            self.conversation_history.append({
                'speaker': 'hiring_manager',
                'message': result.get('message'),
                'timestamp': datetime.now().isoformat()
            })
            
            return {
                'success': True,
                'scenario': scenario_data,
                'ai_response': result,
                'tips': self._get_negotiation_tips('initial_offer')
            }
            
        except Exception as e:
            print(f"Error starting negotiation: {e}")
            return self._get_fallback_start()
    
    def respond_to_candidate(self, candidate_message):
        """
        AI hiring manager responds to candidate's negotiation move
        
        Args:
            candidate_message: What the candidate said
        
        Returns:
            dict with AI response and analysis
        """
        if not self.model or not self.current_scenario:
            return {"error": "Negotiation not started"}
        
        # Add candidate message to history
        self.conversation_history.append({
            'speaker': 'candidate',
            'message': candidate_message,
            'timestamp': datetime.now().isoformat()
        })
        
        # Build conversation context
        conversation_context = "\n".join([
            f"{msg['speaker']}: {msg['message']}" 
            for msg in self.conversation_history[-5:]  # Last 5 messages
        ])
        
        prompt = f"""
        You are a hiring manager in salary negotiation. Respond realistically to the candidate.
        
        Scenario Context:
        - Role: {self.current_scenario.get('role')}
        - Initial Offer: ${self.current_scenario.get('initial_offer'):,}
        - Market Rate: ${self.current_scenario.get('market_rate'):,}
        - Budget Flexibility: 10-15% above initial offer
        
        Conversation so far:
        {conversation_context}
        
        Candidate just said: "{candidate_message}"
        
        Respond as the hiring manager. Be realistic:
        - If they ask for too much (>20% above offer), push back
        - If reasonable (5-15% above), negotiate
        - Consider their experience and competing offers
        - Sometimes offer benefits instead of salary
        - Be willing to meet in the middle
        
        Return JSON with:
        {{
            "message": "Your response (under 100 words)",
            "current_offer": updated_salary_number,
            "tone": "friendly/neutral/firm/final",
            "negotiation_stage": "counter_offer/benefits_discussion/final_offer/accepted/rejected",
            "willingness_to_negotiate": "high/medium/low",
            "alternative_benefits": ["benefit1", "benefit2"] or null
        }}
        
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
            
            result = json.loads(result_text.strip())
            
            self.conversation_history.append({
                'speaker': 'hiring_manager',
                'message': result.get('message'),
                'timestamp': datetime.now().isoformat()
            })
            
            # Analyze candidate's negotiation performance
            performance = self._analyze_candidate_performance(candidate_message)
            
            return {
                'success': True,
                'ai_response': result,
                'performance_feedback': performance,
                'tips': self._get_negotiation_tips(result.get('negotiation_stage'))
            }
            
        except Exception as e:
            print(f"Error in negotiation response: {e}")
            return {"error": str(e)}
    
    def _analyze_candidate_performance(self, message):
        """Analyze how well candidate is negotiating"""
        if not self.model:
            return {"score": 70, "feedback": "Good attempt"}
        
        prompt = f"""
        Analyze this salary negotiation message from a candidate:
        "{message}"
        
        Rate their negotiation skills on these factors (0-100 each):
        
        Return JSON with:
        {{
            "confidence_score": 0-100,
            "professionalism_score": 0-100,
            "data_usage_score": 0-100 (did they use market data?),
            "strategy_score": 0-100,
            "overall_score": 0-100,
            "strengths": ["strength1", "strength2"],
            "weaknesses": ["weakness1", "weakness2"],
            "improvement_tips": ["tip1", "tip2"],
            "what_they_did_well": "brief explanation",
            "what_to_improve": "brief explanation"
        }}
        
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
            print(f"Error analyzing performance: {e}")
            return {"score": 70, "feedback": "Good attempt"}
    
    def get_negotiation_strategies(self, situation):
        """
        Get AI-powered negotiation strategies for specific situations
        
        Args:
            situation: "low_offer", "competing_offer", "benefits_focus", etc.
        
        Returns:
            dict with strategies
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Provide salary negotiation strategies for this situation: {situation}
        
        Return JSON with:
        {{
            "situation": "{situation}",
            "strategies": [
                {{
                    "strategy_name": "name",
                    "description": "what to do",
                    "example_phrases": ["phrase1", "phrase2"],
                    "when_to_use": "timing",
                    "effectiveness": "high/medium/low",
                    "risks": "potential downsides"
                }}
            ],
            "dos": ["do1", "do2", "do3"],
            "donts": ["dont1", "dont2", "dont3"],
            "example_conversation": "sample dialogue"
        }}
        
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
            print(f"Error getting strategies: {e}")
            return {"error": str(e)}
    
    def get_market_data(self, role, location="United States"):
        """
        Get market salary data for negotiation leverage
        
        Args:
            role: Job title
            location: Geographic location
        
        Returns:
            dict with market data
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Provide current market salary data for: {role} in {location}
        
        Return JSON with:
        {{
            "role": "{role}",
            "location": "{location}",
            "salary_ranges": {{
                "entry_level": {{"min": 0, "max": 0, "median": 0}},
                "mid_level": {{"min": 0, "max": 0, "median": 0}},
                "senior_level": {{"min": 0, "max": 0, "median": 0}}
            }},
            "factors_affecting_salary": ["factor1", "factor2"],
            "negotiation_leverage": "what data points to use",
            "typical_benefits": ["benefit1", "benefit2"],
            "market_trend": "growing/stable/declining",
            "data_sources": ["source1", "source2"]
        }}
        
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
            print(f"Error getting market data: {e}")
            return {"error": str(e)}
    
    def end_negotiation_analysis(self):
        """
        Provide comprehensive analysis of the negotiation session
        
        Returns:
            dict with full session analysis
        """
        if not self.model or not self.conversation_history:
            return {"error": "No negotiation to analyze"}
        
        conversation_text = "\n".join([
            f"{msg['speaker']}: {msg['message']}" 
            for msg in self.conversation_history
        ])
        
        prompt = f"""
        Analyze this complete salary negotiation:
        
        {conversation_text}
        
        Return JSON with:
        {{
            "outcome": "successful/partially_successful/unsuccessful",
            "final_offer": salary_number,
            "improvement_percentage": percentage_from_initial,
            "overall_performance_score": 0-100,
            "negotiation_skills_assessment": {{
                "preparation": 0-100,
                "confidence": 0-100,
                "data_usage": 0-100,
                "flexibility": 0-100,
                "professionalism": 0-100
            }},
            "what_went_well": ["point1", "point2"],
            "what_could_improve": ["point1", "point2"],
            "key_moments": ["moment1", "moment2"],
            "lessons_learned": ["lesson1", "lesson2"],
            "recommendations_for_real_negotiation": ["rec1", "rec2"],
            "estimated_real_world_success_rate": "percentage"
        }}
        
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
            
            result = json.loads(result_text.strip())
            result['conversation_history'] = self.conversation_history
            result['scenario'] = self.current_scenario
            
            return result
            
        except Exception as e:
            print(f"Error analyzing negotiation: {e}")
            return {"error": str(e)}
    
    def _get_negotiation_tips(self, stage):
        """Get tips for current negotiation stage"""
        tips = {
            'initial_offer': [
                "Don't accept the first offer immediately",
                "Express enthusiasm for the role first",
                "Ask for time to consider if needed"
            ],
            'counter_offer': [
                "Use market data to support your ask",
                "Be specific with your counter number",
                "Explain your value proposition"
            ],
            'benefits_discussion': [
                "Consider total compensation, not just salary",
                "Ask about signing bonus, equity, PTO",
                "Negotiate multiple items together"
            ],
            'final_offer': [
                "Get everything in writing",
                "Clarify all terms before accepting",
                "Express gratitude regardless of outcome"
            ]
        }
        return tips.get(stage, ["Stay professional", "Be confident", "Know your worth"])
    
    def _get_fallback_start(self):
        """Fallback when AI unavailable"""
        return {
            'success': True,
            'scenario': self.current_scenario,
            'ai_response': {
                'message': f"Thank you for your interest in the {self.current_scenario.get('role')} position. Based on your experience and our budget, we'd like to offer you ${self.current_scenario.get('initial_offer'):,} annually. What are your thoughts?",
                'current_offer': self.current_scenario.get('initial_offer'),
                'tone': 'friendly',
                'negotiation_stage': 'initial_offer'
            },
            'tips': self._get_negotiation_tips('initial_offer')
        }

# Example usage
if __name__ == "__main__":
    negotiator = SalaryNegotiator()
    
    scenario = {
        'role': 'Senior Software Engineer',
        'initial_offer': 120000,
        'market_rate': 135000,
        'your_experience': 5,
        'competing_offer': 'Yes - $130,000',
        'benefits_priority': 'Work-life balance'
    }
    
    # Start negotiation
    start = negotiator.start_negotiation(scenario)
    print("=== NEGOTIATION START ===")
    print(json.dumps(start, indent=2))
    
    # Candidate responds
    response = negotiator.respond_to_candidate(
        "Thank you for the offer. I'm very excited about this opportunity. "
        "Based on my research and experience, I was hoping for something closer to $135,000. "
        "Can we discuss this?"
    )
    print("\n=== AI RESPONSE ===")
    print(json.dumps(response, indent=2))
