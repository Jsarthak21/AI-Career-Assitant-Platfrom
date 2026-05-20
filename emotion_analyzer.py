"""
Emotion & Confidence Analyzer
Analyzes interview responses for emotional cues and confidence
Note: This version analyzes text/voice transcripts. 
Webcam integration would require additional libraries (OpenCV, MediaPipe)
"""

import google.generativeai as genai
import os
from datetime import datetime
import json
from config import Config

class EmotionAnalyzer:
    def __init__(self):
        """Initialize emotion analyzer with AI model"""
        api_key = Config.GEMINI_API_KEY
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
            print(f"✅ Emotion Analyzer initialized with {Config.GEMINI_MODEL}")
        else:
            self.model = None
            print("⚠️  Emotion Analyzer: No API key, using fallback mode")
    
    def analyze_text_emotion(self, text_response):
        """
        Analyze emotional tone and confidence from text
        
        Args:
            text_response: Interview answer text
        
        Returns:
            dict with emotion analysis
        """
        if not self.model:
            return self._get_fallback_analysis()
        
        prompt = f"""
        Analyze the emotional tone and confidence level in this interview response:
        
        "{text_response}"
        
        Return JSON with:
        {{
            "confidence_level": 0-100,
            "emotional_tone": "confident/nervous/enthusiastic/defensive/neutral",
            "detected_emotions": {{
                "confidence": 0-100,
                "nervousness": 0-100,
                "enthusiasm": 0-100,
                "authenticity": 0-100,
                "professionalism": 0-100
            }},
            "linguistic_indicators": {{
                "filler_words_count": number,
                "hedging_phrases": ["phrase1", "phrase2"],
                "power_words_used": ["word1", "word2"],
                "sentence_structure": "complex/simple/varied",
                "vocabulary_level": "basic/intermediate/advanced"
            }},
            "confidence_indicators": {{
                "positive_signs": ["sign1", "sign2"],
                "negative_signs": ["sign1", "sign2"]
            }},
            "body_language_predictions": {{
                "likely_posture": "confident/slouched/tense",
                "likely_eye_contact": "strong/moderate/weak",
                "likely_gestures": "natural/excessive/minimal"
            }},
            "improvement_suggestions": ["suggestion1", "suggestion2"],
            "overall_impression": "brief summary",
            "interviewer_perception": "how interviewer likely perceives this"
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
            result['analysis_timestamp'] = datetime.now().isoformat()
            
            return result
            
        except Exception as e:
            print(f"Error analyzing emotion: {e}")
            return self._get_fallback_analysis()
    
    def analyze_voice_characteristics(self, voice_description):
        """
        Analyze voice characteristics for confidence
        
        Args:
            voice_description: Description of voice (pace, tone, volume, etc.)
                Example: "Speaking quickly, high pitch, quiet volume"
        
        Returns:
            dict with voice analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Analyze these voice characteristics for interview performance:
        
        Voice Description: {voice_description}
        
        Return JSON with:
        {{
            "voice_confidence_score": 0-100,
            "pace_analysis": {{
                "assessment": "too_fast/good/too_slow",
                "words_per_minute_estimate": number,
                "recommendation": "advice"
            }},
            "tone_analysis": {{
                "pitch_level": "high/moderate/low",
                "variation": "monotone/varied/dynamic",
                "energy_level": "low/moderate/high",
                "recommendation": "advice"
            }},
            "volume_analysis": {{
                "level": "quiet/moderate/loud",
                "consistency": "consistent/varies",
                "recommendation": "advice"
            }},
            "clarity_score": 0-100,
            "overall_voice_impression": "professional/nervous/confident/etc",
            "improvement_tips": ["tip1", "tip2", "tip3"]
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
            print(f"Error analyzing voice: {e}")
            return {"error": str(e)}
    
    def analyze_communication_patterns(self, multiple_responses):
        """
        Analyze patterns across multiple responses
        
        Args:
            multiple_responses: list of response texts
        
        Returns:
            dict with pattern analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        responses_text = "\n\n".join([
            f"Response {i+1}: {resp}" 
            for i, resp in enumerate(multiple_responses)
        ])
        
        prompt = f"""
        Analyze communication patterns across these interview responses:
        
        {responses_text}
        
        Return JSON with:
        {{
            "consistency_score": 0-100,
            "confidence_trend": "improving/declining/stable",
            "energy_trend": "increasing/decreasing/stable",
            "communication_style": "conversational/formal/technical/mixed",
            "strengths_observed": ["strength1", "strength2"],
            "weaknesses_observed": ["weakness1", "weakness2"],
            "nervous_habits_detected": ["habit1", "habit2"],
            "improvement_over_time": "yes/no/unclear",
            "overall_trajectory": "positive/negative/neutral",
            "recommendations": ["rec1", "rec2", "rec3"]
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
            print(f"Error analyzing patterns: {e}")
            return {"error": str(e)}
    
    def get_confidence_building_tips(self, weakness_area):
        """
        Get personalized tips for building confidence
        
        Args:
            weakness_area: "nervousness", "low_energy", "monotone", etc.
        
        Returns:
            dict with confidence building strategies
        """
        if not self.model:
            return {"tips": ["Practice regularly", "Deep breathing exercises"]}
        
        prompt = f"""
        Provide confidence-building strategies for: {weakness_area}
        
        Return JSON with:
        {{
            "immediate_techniques": [
                {{
                    "technique": "name",
                    "how_to": "step by step",
                    "when_to_use": "timing",
                    "effectiveness": "high/medium/low"
                }}
            ],
            "practice_exercises": ["exercise1", "exercise2"],
            "mindset_shifts": ["shift1", "shift2"],
            "physical_techniques": ["technique1", "technique2"],
            "long_term_strategies": ["strategy1", "strategy2"],
            "success_stories": "brief example of someone who overcame this"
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
            print(f"Error getting tips: {e}")
            return {"tips": ["Practice regularly", "Deep breathing exercises"]}
    
    def simulate_body_language_analysis(self, self_description):
        """
        Simulate body language analysis based on self-description
        (In production, this would use webcam + computer vision)
        
        Args:
            self_description: User's description of their body language
                Example: "I tend to fidget, avoid eye contact, slouch"
        
        Returns:
            dict with body language analysis
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Analyze this body language description for interview performance:
        
        "{self_description}"
        
        Return JSON with:
        {{
            "body_language_score": 0-100,
            "posture_assessment": {{
                "current": "description",
                "impact": "how it affects perception",
                "improvement": "what to do"
            }},
            "eye_contact_assessment": {{
                "current": "description",
                "impact": "how it affects perception",
                "improvement": "what to do"
            }},
            "gestures_assessment": {{
                "current": "description",
                "impact": "how it affects perception",
                "improvement": "what to do"
            }},
            "nervous_habits": ["habit1", "habit2"],
            "positive_aspects": ["aspect1", "aspect2"],
            "priority_improvements": ["improvement1", "improvement2"],
            "practice_exercises": ["exercise1", "exercise2"],
            "confidence_projection": "low/moderate/high"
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
            print(f"Error analyzing body language: {e}")
            return {"error": str(e)}
    
    def generate_confidence_report(self, session_data):
        """
        Generate comprehensive confidence report
        
        Args:
            session_data: dict with all session analyses
        
        Returns:
            dict with comprehensive report
        """
        if not self.model:
            return {"error": "AI model not available"}
        
        prompt = f"""
        Generate a comprehensive confidence and emotion report:
        
        Session Data:
        {json.dumps(session_data, indent=2)}
        
        Return JSON with:
        {{
            "overall_confidence_score": 0-100,
            "emotional_intelligence_score": 0-100,
            "communication_effectiveness": 0-100,
            "key_strengths": ["strength1", "strength2", "strength3"],
            "key_weaknesses": ["weakness1", "weakness2", "weakness3"],
            "confidence_trajectory": "improving/stable/declining",
            "most_confident_moments": ["moment1", "moment2"],
            "least_confident_moments": ["moment1", "moment2"],
            "personalized_action_plan": {{
                "week_1": ["action1", "action2"],
                "week_2": ["action1", "action2"],
                "week_3": ["action1", "action2"],
                "week_4": ["action1", "action2"]
            }},
            "predicted_interview_success_rate": "percentage",
            "comparison_to_average": "above/average/below",
            "motivational_message": "encouraging message"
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
            result['report_generated'] = datetime.now().isoformat()
            
            return result
            
        except Exception as e:
            print(f"Error generating report: {e}")
            return {"error": str(e)}
    
    def _get_fallback_analysis(self):
        """Fallback analysis when AI unavailable"""
        return {
            "confidence_level": 70,
            "emotional_tone": "neutral",
            "detected_emotions": {
                "confidence": 70,
                "nervousness": 30,
                "enthusiasm": 60,
                "authenticity": 75,
                "professionalism": 80
            },
            "linguistic_indicators": {
                "filler_words_count": 3,
                "hedging_phrases": ["I think", "maybe"],
                "power_words_used": ["achieved", "led"],
                "sentence_structure": "varied",
                "vocabulary_level": "intermediate"
            },
            "confidence_indicators": {
                "positive_signs": ["Clear communication", "Specific examples"],
                "negative_signs": ["Some hesitation", "Filler words"]
            },
            "body_language_predictions": {
                "likely_posture": "confident",
                "likely_eye_contact": "moderate",
                "likely_gestures": "natural"
            },
            "improvement_suggestions": [
                "Reduce filler words",
                "Use more confident language",
                "Provide more specific examples"
            ],
            "overall_impression": "Generally confident with room for improvement",
            "interviewer_perception": "Competent candidate with good potential",
            "analysis_timestamp": datetime.now().isoformat()
        }

# Example usage
if __name__ == "__main__":
    analyzer = EmotionAnalyzer()
    
    # Analyze text emotion
    response_text = """
    I think I would be a good fit for this role because, um, I have about 3 years 
    of experience in Python development. I've worked on several projects where I, 
    you know, led the backend development and achieved significant performance improvements.
    """
    
    analysis = analyzer.analyze_text_emotion(response_text)
    print("=== EMOTION ANALYSIS ===")
    print(json.dumps(analysis, indent=2))
    
    # Analyze voice
    voice_desc = "Speaking quickly, moderate volume, slightly high pitch, some variation in tone"
    voice_analysis = analyzer.analyze_voice_characteristics(voice_desc)
    print("\n=== VOICE ANALYSIS ===")
    print(json.dumps(voice_analysis, indent=2))
