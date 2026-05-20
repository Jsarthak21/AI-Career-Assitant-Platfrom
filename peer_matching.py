"""
Peer Interview Practice Matching System
Matches users for mock interview practice
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
import random
from config import Config

class PeerMatcher:
    def __init__(self):
        """Initialize peer matcher with AI model"""
        api_key = Config.GEMINI_API_KEY
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
            print(f"✅ Peer Matcher initialized with {Config.GEMINI_MODEL}")
        else:
            self.model = None
            print("⚠️  Peer Matcher: No API key, using fallback mode")
    
    def find_matches(self, user_profile, available_users):
        """
        Find best peer matches for interview practice
        
        Args:
            user_profile: dict with:
                - user_id
                - experience_level: entry/mid/senior
                - target_role: desired role
                - industry: industry
                - skills: list of skills
                - availability: time slots
                - timezone: user timezone
                - practice_goals: what they want to practice
            
            available_users: list of other user profiles
        
        Returns:
            dict with ranked matches
        """
        if not available_users:
            return {"matches": [], "message": "No users available for matching"}
        
        if not self.model:
            return self._get_simple_matches(user_profile, available_users)
        
        # Prepare data for AI matching
        user_data = json.dumps(user_profile, indent=2)
        available_data = json.dumps(available_users, indent=2)
        
        prompt = f"""
        Match this user with the best peer interview practice partners:
        
        User Profile:
        {user_data}
        
        Available Users:
        {available_data}
        
        Return JSON with:
        {{
            "matches": [
                {{
                    "user_id": "matched user id",
                    "match_score": 0-100,
                    "compatibility_factors": {{
                        "experience_match": 0-100,
                        "role_similarity": 0-100,
                        "skill_overlap": 0-100,
                        "availability_match": 0-100,
                        "goal_alignment": 0-100
                    }},
                    "why_good_match": "explanation",
                    "practice_suggestions": ["what to practice together"],
                    "potential_challenges": ["any concerns"],
                    "recommended_format": "technical/behavioral/mixed"
                }}
            ],
            "matching_strategy": "explanation of matching logic",
            "alternative_options": "if no perfect matches"
        }}
        
        Rank matches by overall compatibility. Return top 5 matches.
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
            result['matched_at'] = datetime.now().isoformat()
            
            return result
            
        except Exception as e:
            print(f"Error finding matches: {e}")
            return self._get_simple_matches(user_profile, available_users)
    
    def generate_practice_plan(self, user1_profile, user2_profile):
        """
        Generate structured practice plan for matched pair
        
        Args:
            user1_profile: First user's profile
            user2_profile: Second user's profile
        
        Returns:
            dict with practice plan
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Create a structured interview practice plan for these two matched users:
        
        User 1:
        {json.dumps(user1_profile, indent=2)}
        
        User 2:
        {json.dumps(user2_profile, indent=2)}
        
        Return JSON with:
        {{
            "session_structure": {{
                "duration": "recommended minutes",
                "format": "description",
                "rounds": [
                    {{
                        "round_number": 1,
                        "interviewer": "user1/user2",
                        "interviewee": "user2/user1",
                        "focus": "technical/behavioral/etc",
                        "duration": "minutes",
                        "sample_questions": ["q1", "q2", "q3"]
                    }}
                ]
            }},
            "preparation_tips": {{
                "for_user1": ["tip1", "tip2"],
                "for_user2": ["tip1", "tip2"]
            }},
            "evaluation_criteria": ["criteria1", "criteria2"],
            "feedback_guidelines": "how to give constructive feedback",
            "follow_up_activities": ["activity1", "activity2"],
            "success_metrics": "how to measure improvement"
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
            print(f"Error generating practice plan: {e}")
            return {"error": str(e)}
    
    def analyze_peer_session(self, session_data):
        """
        Analyze completed peer practice session
        
        Args:
            session_data: dict with:
                - user1_performance: ratings and notes
                - user2_performance: ratings and notes
                - session_duration: minutes
                - questions_covered: list
                - feedback_exchanged: dict
        
        Returns:
            dict with session analysis
        """
        if not self.model:
            return {"message": "Session completed successfully"}
        
        prompt = f"""
        Analyze this peer interview practice session:
        
        {json.dumps(session_data, indent=2)}
        
        Return JSON with:
        {{
            "session_quality_score": 0-100,
            "user1_analysis": {{
                "performance_score": 0-100,
                "strengths": ["strength1", "strength2"],
                "improvements": ["area1", "area2"],
                "interviewing_skills": 0-100,
                "feedback_quality": 0-100
            }},
            "user2_analysis": {{
                "performance_score": 0-100,
                "strengths": ["strength1", "strength2"],
                "improvements": ["area1", "area2"],
                "interviewing_skills": 0-100,
                "feedback_quality": 0-100
            }},
            "partnership_effectiveness": "how well they worked together",
            "key_learnings": ["learning1", "learning2"],
            "recommendations_for_next_session": ["rec1", "rec2"],
            "should_practice_again": "yes/no/maybe with explanation"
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
            print(f"Error analyzing session: {e}")
            return {"message": "Session completed successfully"}
    
    def get_feedback_guidelines(self, feedback_type="general"):
        """
        Get guidelines for giving effective peer feedback
        
        Args:
            feedback_type: general/technical/behavioral
        
        Returns:
            dict with feedback guidelines
        """
        if not self.model:
            return {"guidelines": ["Be specific", "Be constructive", "Be kind"]}
        
        prompt = f"""
        Provide guidelines for giving effective peer feedback in {feedback_type} interviews.
        
        Return JSON with:
        {{
            "core_principles": ["principle1", "principle2"],
            "what_to_focus_on": ["aspect1", "aspect2"],
            "how_to_deliver": {{
                "positive_feedback": "approach",
                "constructive_criticism": "approach",
                "specific_examples": "why important"
            }},
            "feedback_structure": "recommended format",
            "common_mistakes": ["mistake1", "mistake2"],
            "example_good_feedback": "sample",
            "example_bad_feedback": "sample with explanation why it's bad",
            "tips_for_receiving_feedback": ["tip1", "tip2"]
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
            print(f"Error getting guidelines: {e}")
            return {"guidelines": ["Be specific", "Be constructive", "Be kind"]}
    
    def calculate_compatibility_score(self, user1, user2):
        """
        Calculate compatibility score between two users
        
        Args:
            user1: First user profile
            user2: Second user profile
        
        Returns:
            dict with compatibility breakdown
        """
        # Simple algorithm (can be enhanced with ML)
        score = 0
        factors = {}
        
        # Experience level match (30 points)
        exp_levels = {'entry': 1, 'mid': 2, 'senior': 3}
        exp_diff = abs(exp_levels.get(user1.get('experience_level', 'mid'), 2) - 
                      exp_levels.get(user2.get('experience_level', 'mid'), 2))
        exp_score = max(0, 30 - (exp_diff * 15))
        score += exp_score
        factors['experience_match'] = exp_score
        
        # Role similarity (25 points)
        role_score = 25 if user1.get('target_role') == user2.get('target_role') else 10
        score += role_score
        factors['role_similarity'] = role_score
        
        # Skill overlap (25 points)
        skills1 = set(user1.get('skills', []))
        skills2 = set(user2.get('skills', []))
        if skills1 and skills2:
            overlap = len(skills1 & skills2) / max(len(skills1), len(skills2))
            skill_score = int(overlap * 25)
        else:
            skill_score = 10
        score += skill_score
        factors['skill_overlap'] = skill_score
        
        # Timezone compatibility (20 points)
        tz_score = 20 if user1.get('timezone') == user2.get('timezone') else 10
        score += tz_score
        factors['timezone_match'] = tz_score
        
        return {
            'overall_score': score,
            'factors': factors,
            'recommendation': 'Excellent match' if score >= 80 else 
                            'Good match' if score >= 60 else 
                            'Fair match' if score >= 40 else 'Poor match'
        }
    
    def _get_simple_matches(self, user_profile, available_users):
        """Simple matching when AI unavailable"""
        matches = []
        
        for other_user in available_users[:5]:  # Top 5
            compatibility = self.calculate_compatibility_score(user_profile, other_user)
            
            matches.append({
                'user_id': other_user.get('user_id'),
                'match_score': compatibility['overall_score'],
                'compatibility_factors': compatibility['factors'],
                'why_good_match': f"Compatible experience level and skills",
                'practice_suggestions': ["Technical interviews", "Behavioral questions"],
                'potential_challenges': [],
                'recommended_format': "mixed"
            })
        
        # Sort by score
        matches.sort(key=lambda x: x['match_score'], reverse=True)
        
        return {
            'matches': matches,
            'matching_strategy': 'Experience level and skill-based matching',
            'matched_at': datetime.now().isoformat()
        }

# Example usage
if __name__ == "__main__":
    matcher = PeerMatcher()
    
    # User looking for match
    user = {
        'user_id': 'user123',
        'experience_level': 'mid',
        'target_role': 'Software Engineer',
        'industry': 'Technology',
        'skills': ['Python', 'JavaScript', 'React', 'SQL'],
        'availability': ['Mon 6pm', 'Wed 7pm', 'Sat 2pm'],
        'timezone': 'PST',
        'practice_goals': ['Technical interviews', 'System design']
    }
    
    # Available users
    available = [
        {
            'user_id': 'user456',
            'experience_level': 'mid',
            'target_role': 'Software Engineer',
            'industry': 'Technology',
            'skills': ['Python', 'Java', 'AWS', 'SQL'],
            'availability': ['Mon 6pm', 'Thu 7pm'],
            'timezone': 'PST',
            'practice_goals': ['Technical interviews', 'Coding challenges']
        },
        {
            'user_id': 'user789',
            'experience_level': 'senior',
            'target_role': 'Tech Lead',
            'industry': 'Technology',
            'skills': ['Python', 'System Design', 'Leadership'],
            'availability': ['Sat 2pm', 'Sun 10am'],
            'timezone': 'EST',
            'practice_goals': ['Leadership interviews', 'System design']
        }
    ]
    
    matches = matcher.find_matches(user, available)
    print("=== PEER MATCHES ===")
    print(json.dumps(matches, indent=2))
