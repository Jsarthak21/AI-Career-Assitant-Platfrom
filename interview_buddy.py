"""
AI Interview Buddy - Real-Time Interview Assistance
Provides real-time suggestions during interviews
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from config import Config

class InterviewBuddy:
    def __init__(self):
        """Initialize interview buddy with AI model"""
        api_key = Config.GEMINI_API_KEY
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
            print(f"✅ Interview Buddy initialized with {Config.GEMINI_MODEL}")
        else:
            self.model = None
            print("⚠️  Interview Buddy: No API key, using fallback mode")
        
        self.interview_context = {}
        self.conversation_log = []
    
    def start_interview_session(self, interview_info):
        """
        Start a new interview assistance session
        
        Args:
            interview_info: dict with:
                - company: Company name
                - role: Job title
                - interviewer_name: If known
                - interview_type: technical/behavioral/case/etc
                - your_background: Brief summary
        
        Returns:
            dict with session info and initial tips
        """
        self.interview_context = interview_info
        self.conversation_log = []
        
        if not self.model:
            return self._get_fallback_tips()
        
        prompt = f"""
        Prepare interview assistance for:
        Company: {interview_info.get('company')}
        Role: {interview_info.get('role')}
        Interview Type: {interview_info.get('interview_type')}
        
        Provide JSON with:
        {{
            "key_talking_points": ["point1", "point2", "point3"],
            "company_insights": "brief company info",
            "common_questions_to_expect": ["q1", "q2", "q3"],
            "your_strengths_to_highlight": ["strength1", "strength2"],
            "red_flags_to_avoid": ["flag1", "flag2"],
            "opening_strategy": "how to start strong",
            "closing_strategy": "how to end strong"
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
            result['session_started'] = datetime.now().isoformat()
            
            return {'success': True, 'preparation': result}
            
        except Exception as e:
            print(f"Error starting session: {e}")
            return self._get_fallback_tips()
    
    def get_real_time_suggestion(self, interviewer_question, context=None):
        """
        Get real-time suggestion for answering a question
        
        Args:
            interviewer_question: What the interviewer just asked
            context: Additional context about the conversation
        
        Returns:
            dict with suggestions
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        # Log the question
        self.conversation_log.append({
            'type': 'question',
            'content': interviewer_question,
            'timestamp': datetime.now().isoformat()
        })
        
        # Build context from previous conversation
        recent_context = "\n".join([
            f"{log['type']}: {log['content']}" 
            for log in self.conversation_log[-5:]
        ])
        
        prompt = f"""
        You are an interview coach providing REAL-TIME assistance.
        
        Interview Context:
        Company: {self.interview_context.get('company')}
        Role: {self.interview_context.get('role')}
        Type: {self.interview_context.get('interview_type')}
        
        Recent Conversation:
        {recent_context}
        
        Interviewer just asked: "{interviewer_question}"
        
        Provide QUICK, ACTIONABLE suggestions (under 150 words total):
        
        Return JSON with:
        {{
            "question_type": "technical/behavioral/situational/etc",
            "key_points_to_cover": ["point1", "point2", "point3"],
            "suggested_structure": "how to structure answer (STAR, etc)",
            "example_opening": "strong opening line",
            "things_to_mention": ["thing1", "thing2"],
            "things_to_avoid": ["avoid1", "avoid2"],
            "time_to_spend": "30 seconds/1 minute/2 minutes",
            "confidence_booster": "encouraging note",
            "follow_up_opportunity": "how to turn this into a strength"
        }}
        
        Return ONLY valid JSON. Be concise - this is real-time!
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
            print(f"Error getting suggestion: {e}")
            return {"error": str(e)}
    
    def get_real_time_help(self, question):
        """
        Alias for get_real_time_suggestion for backward compatibility
        
        Args:
            question: The interview question needing help
        
        Returns:
            dict with help suggestions
        """
        result = self.get_real_time_suggestion(question)
        
        # Transform the result to match expected format
        if 'error' in result:
            return result
        
        return {
            'approach': result.get('suggested_structure', 'Use STAR method'),
            'key_points': result.get('key_points_to_cover', []),
            'example_answer': result.get('example_opening', ''),
            'tips': result.get('things_to_mention', []) + [result.get('confidence_booster', '')]
        }
    
    def analyze_your_answer(self, your_answer):
        """
        Quick analysis of your answer for improvement
        
        Args:
            your_answer: What you just said
        
        Returns:
            dict with quick feedback
        """
        if not self.model:
            return {"score": 75, "feedback": "Good answer"}
        
        # Log your answer
        self.conversation_log.append({
            'type': 'answer',
            'content': your_answer,
            'timestamp': datetime.now().isoformat()
        })
        
        prompt = f"""
        Quickly analyze this interview answer:
        "{your_answer}"
        
        Return JSON with:
        {{
            "quick_score": 0-100,
            "what_was_good": "brief positive",
            "what_to_improve": "brief improvement",
            "missed_opportunity": "what could have been added",
            "next_answer_tip": "tip for next question"
        }}
        
        Keep it BRIEF - this is real-time feedback!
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
            print(f"Error analyzing answer: {e}")
            return {"score": 75, "feedback": "Good answer"}
    
    def get_emergency_help(self, situation):
        """
        Emergency help for difficult situations
        
        Args:
            situation: "dont_know_answer", "technical_stuck", "awkward_silence", etc.
        
        Returns:
            dict with emergency strategies
        """
        if not self.model:
            return {"tip": "Stay calm and be honest"}
        
        prompt = f"""
        EMERGENCY interview help for: {situation}
        
        Provide IMMEDIATE, PRACTICAL advice:
        
        Return JSON with:
        {{
            "immediate_action": "what to say/do RIGHT NOW",
            "recovery_strategy": "how to recover gracefully",
            "example_phrases": ["phrase1", "phrase2"],
            "what_not_to_do": "critical mistakes to avoid",
            "turn_it_positive": "how to turn this around"
        }}
        
        Be QUICK and PRACTICAL!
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
            print(f"Error getting emergency help: {e}")
            return {"tip": "Stay calm and be honest"}
    
    def suggest_questions_to_ask(self, interview_stage="end"):
        """
        Suggest good questions for candidate to ask
        
        Args:
            interview_stage: beginning/middle/end
        
        Returns:
            dict with question suggestions
        """
        if not self.model:
            return {"questions": ["What does success look like in this role?"]}
        
        prompt = f"""
        Suggest smart questions for candidate to ask at {interview_stage} of interview.
        
        Context:
        Company: {self.interview_context.get('company')}
        Role: {self.interview_context.get('role')}
        
        Return JSON with:
        {{
            "questions": [
                {{
                    "question": "the question",
                    "why_ask": "why this is a good question",
                    "what_it_shows": "what it demonstrates about you",
                    "expected_answer_type": "what to listen for"
                }}
            ],
            "questions_to_avoid": ["bad question 1", "bad question 2"],
            "timing_tip": "when to ask these"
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
            print(f"Error suggesting questions: {e}")
            return {"questions": ["What does success look like in this role?"]}
    
    def get_body_language_tips(self):
        """Get real-time body language reminders"""
        return {
            "posture": "Sit up straight, lean slightly forward",
            "eye_contact": "Maintain 70-80% eye contact",
            "hands": "Use natural gestures, avoid fidgeting",
            "facial_expression": "Smile naturally, show engagement",
            "voice": "Speak clearly, moderate pace",
            "energy": "Match interviewer's energy level",
            "breathing": "Take deep breaths if nervous"
        }
    
    def end_session_analysis(self):
        """
        Comprehensive analysis after interview ends
        
        Returns:
            dict with full session analysis
        """
        if not self.model or not self.conversation_log:
            return {"message": "No interview data to analyze"}
        
        conversation_text = "\n".join([
            f"{log['type']}: {log['content']}" 
            for log in self.conversation_log
        ])
        
        prompt = f"""
        Analyze this complete interview session:
        
        {conversation_text}
        
        Return JSON with:
        {{
            "overall_performance": 0-100,
            "strengths_demonstrated": ["strength1", "strength2"],
            "areas_for_improvement": ["area1", "area2"],
            "best_moments": ["moment1", "moment2"],
            "missed_opportunities": ["opportunity1", "opportunity2"],
            "interviewer_engagement_level": "high/medium/low",
            "likely_outcome": "strong_yes/yes/maybe/no",
            "follow_up_recommendations": ["action1", "action2"],
            "what_to_do_differently_next_time": ["tip1", "tip2"],
            "estimated_success_probability": "percentage"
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
            result['session_duration'] = len(self.conversation_log)
            result['interview_context'] = self.interview_context
            
            return result
            
        except Exception as e:
            print(f"Error analyzing session: {e}")
            return {"message": "Analysis unavailable"}
    
    def _get_fallback_tips(self):
        """Fallback tips when AI unavailable"""
        return {
            'success': True,
            'preparation': {
                'key_talking_points': [
                    "Your relevant experience",
                    "Your key achievements",
                    "Why you're interested in this role"
                ],
                'company_insights': "Research the company's recent news and values",
                'common_questions_to_expect': [
                    "Tell me about yourself",
                    "Why do you want this role?",
                    "What are your strengths?"
                ],
                'your_strengths_to_highlight': [
                    "Technical skills",
                    "Problem-solving ability",
                    "Team collaboration"
                ],
                'red_flags_to_avoid': [
                    "Speaking negatively about past employers",
                    "Being unprepared with questions",
                    "Appearing disinterested"
                ],
                'opening_strategy': "Start with enthusiasm and a brief, relevant introduction",
                'closing_strategy': "Ask thoughtful questions and express genuine interest"
            }
        }

# Example usage
if __name__ == "__main__":
    buddy = InterviewBuddy()
    
    # Start session
    interview_info = {
        'company': 'Google',
        'role': 'Software Engineer',
        'interview_type': 'technical',
        'your_background': '3 years Python development'
    }
    
    session = buddy.start_interview_session(interview_info)
    print("=== SESSION START ===")
    print(json.dumps(session, indent=2))
    
    # Get real-time help
    suggestion = buddy.get_real_time_suggestion(
        "Tell me about a time you solved a difficult technical problem"
    )
    print("\n=== REAL-TIME SUGGESTION ===")
    print(json.dumps(suggestion, indent=2))
