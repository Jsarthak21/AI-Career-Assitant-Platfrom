"""
Enhanced Interview Analyzer Module (Google Interview Warmup Style)
Generates 5 questions at once and provides comprehensive AI-powered analysis
"""

import google.generativeai as genai
import re, json
from datetime import datetime
import os

class InterviewAnalyzer:
    def __init__(self):
        # ✅ Get API key from environment variable (same as resume analyzer)
        api_key = os.environ.get('GEMINI_API_KEY', 'AIzaSyCAjxNnvIyvHwokFB4hDVk93U2lp5C_NIk')

        if not api_key or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key. Please set GEMINI_API_KEY environment variable.")

        genai.configure(api_key=api_key)

        # ✅ Use the correct, supported Gemini 2.5 model
        self.model = genai.GenerativeModel("models/gemini-2.5-flash")
        print("✅ Gemini InterviewAnalyzer initialized with models/gemini-2.5-flash")

    def generate_questions(self, role="Software Engineer", difficulty="Medium"):
        """Generate 5 interview questions at once (like Google Interview Warmup)"""
        
        # Define question length and complexity based on difficulty
        if difficulty == "Easy":
            length_instruction = "Keep questions SHORT (1 sentence, max 15 words). Make them straightforward and easy to understand."
        elif difficulty == "Medium":
            length_instruction = "Keep questions CONCISE (1-2 sentences, max 20 words). Make them moderately challenging."
        else:  # Hard
            length_instruction = "Keep questions SHORT but TRICKY (1 sentence, max 15 words). Make them thought-provoking and challenging."
        
        prompt = f"""
        You are a professional interviewer for a {role} position.
        Generate 5 diverse {difficulty}-level interview questions.
        
        IMPORTANT: {length_instruction}
        
        Question types:
        1. Technical - Role-specific technical knowledge
        2. Behavioral - Past behavior and situations
        3. Problem-Solving - Approach to challenges
        4. Experience - Past projects and achievements
        5. Motivation - Career goals and interests
        
        Return ONLY a JSON array:
        [
            {{
                "id": 1,
                "question": "Short question here?",
                "type": "Technical",
                "category": "{role}",
                "difficulty": "{difficulty}"
            }},
            {{
                "id": 2,
                "question": "Short question here?",
                "type": "Behavioral",
                "category": "{role}",
                "difficulty": "{difficulty}"
            }},
            {{
                "id": 3,
                "question": "Short question here?",
                "type": "Problem-Solving",
                "category": "{role}",
                "difficulty": "{difficulty}"
            }},
            {{
                "id": 4,
                "question": "Short question here?",
                "type": "Experience",
                "category": "{role}",
                "difficulty": "{difficulty}"
            }},
            {{
                "id": 5,
                "question": "Short question here?",
                "type": "Motivation",
                "category": "{role}",
                "difficulty": "{difficulty}"
            }}
        ]
        
        Examples for {difficulty}:
        Easy: "What is your favorite programming language?"
        Medium: "How do you handle conflicting priorities?"
        Hard: "Design a scalable system for 1M concurrent users."
        """

        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            print(f"🔍 Raw AI Response (questions): {text[:300]}...")
            
            # Clean JSON response
            text = re.sub(r"```(json)?", "", text).strip()
            if '[' in text and ']' in text:
                text = text[text.find("["):text.rfind("]")+1]
                questions = json.loads(text)
                
                # Validate and ensure we have 5 questions
                if questions and len(questions) >= 5:
                    print(f"✅ Generated {len(questions)} questions successfully")
                    return questions[:5]
                elif questions and len(questions) > 0:
                    # If less than 5, pad with generic questions
                    print(f"⚠️ Only {len(questions)} questions generated, padding to 5")
                    while len(questions) < 5:
                        questions.append({
                            "id": len(questions) + 1,
                            "question": f"Tell me about a challenging project you worked on as a {role}.",
                            "type": "Experience",
                            "category": role,
                            "difficulty": difficulty
                        })
                    return questions[:5]
        except Exception as e:
            print(f"❌ Gemini generate_questions failed: {e}")
        
        # Fallback: Return 5 generic questions
        print("⚠️ Using fallback questions")
        return self._get_fallback_questions(role, difficulty)
    
    def _get_fallback_questions(self, role, difficulty):
        """Fallback questions if AI fails"""
        return [
            {
                "id": 1,
                "question": f"What are the key technical skills and technologies you use as a {role}?",
                "type": "Technical",
                "category": role,
                "difficulty": difficulty
            },
            {
                "id": 2,
                "question": "Describe a time when you faced a difficult challenge at work. How did you handle it?",
                "type": "Behavioral",
                "category": role,
                "difficulty": difficulty
            },
            {
                "id": 3,
                "question": f"How would you approach solving a complex problem in your role as a {role}?",
                "type": "Problem-Solving",
                "category": role,
                "difficulty": difficulty
            },
            {
                "id": 4,
                "question": f"Tell me about your most significant project or achievement as a {role}.",
                "type": "Experience",
                "category": role,
                "difficulty": difficulty
            },
            {
                "id": 5,
                "question": f"Why are you interested in working as a {role}, and what motivates you in this field?",
                "type": "Motivation",
                "category": role,
                "difficulty": difficulty
            }
        ]

    def analyze_all_answers(self, questions_and_answers):
        """Analyze all 5 answers together and provide comprehensive report"""
        prompt = f"""
        Evaluate all 5 interview answers comprehensively.
        
        Questions and Answers:
        {json.dumps(questions_and_answers, indent=2)}
        
        Provide a comprehensive analysis for ALL 5 questions.
        
        Return JSON with this structure:
        {{
            "overall_score": 75,
            "overall_explanation": "Summary of overall performance across all questions",
            "questions": [
                {{
                    "question_number": 1,
                    "question": "...",
                    "type": "Technical",
                    "fluency_score": 75,
                    "technical_score": 70,
                    "confidence_score": 80,
                    "overall_score": 75,
                    "brief_feedback": "Short feedback for this answer"
                }},
                ... (repeat for all 5 questions)
            ],
            "strengths": ["strength 1", "strength 2", "strength 3"],
            "areas_for_improvement": ["area 1", "area 2", "area 3"],
            "suggestions": ["suggestion 1", "suggestion 2", "suggestion 3"],
            "ai_generated_probability": 15,
            "authenticity_remarks": "Overall authenticity assessment"
        }}
        
        Ensure all scores are 1-100 (never 0).
        """
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            print(f"🔍 Raw AI Response (all answers): {text[:500]}...")
            
            text = re.sub(r"```(json)?", "", text).strip()
            text = text[text.find("{"):text.rfind("}")+1]
            
            analysis = json.loads(text)
            
            # Validate scores
            analysis["overall_score"] = max(int(analysis.get("overall_score", 50)), 1)
            
            for q in analysis.get("questions", []):
                q["fluency_score"] = max(int(q.get("fluency_score", 50)), 1)
                q["technical_score"] = max(int(q.get("technical_score", 50)), 1)
                q["confidence_score"] = max(int(q.get("confidence_score", 50)), 1)
                q["overall_score"] = max(int(q.get("overall_score", 50)), 1)
            
            print(f"✅ Analyzed all {len(analysis.get('questions', []))} answers")
            
            return {
                "success": True,
                "analysis": analysis,
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            print(f"❌ Gemini analyze_all_answers failed: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def analyze_answer(self, question_data, transcript):
        """Comprehensive AI-powered answer analysis"""
        question = question_data.get("question", "N/A")
        category = question_data.get("category", "General")
        difficulty = question_data.get("difficulty", "Medium")
        question_type = question_data.get("type", "General")

        prompt = f"""
        Evaluate the following interview answer in detail.

        Question: {question}
        Question Type: {question_type}
        Role: {category}
        Difficulty: {difficulty}
        Answer: {transcript}

        IMPORTANT: You MUST provide numeric scores between 1-100 (never 0 unless the answer is completely empty).
        Also detect if this answer appears to be AI-generated or copied from AI tools.

        Provide a comprehensive evaluation with scores and detailed explanations.

        Return JSON only with this exact structure (ensure all scores are numbers, not strings):
        {{
            "fluency_score": 75,
            "fluency_explanation": "Detailed explanation of why this fluency score was given, mentioning specific aspects like clarity, grammar, flow, and articulation.",
            "technical_score": 70,
            "technical_explanation": "Detailed explanation of why this technical score was given, mentioning accuracy, depth of knowledge, use of terminology, and relevance to the role.",
            "confidence_score": 80,
            "confidence_explanation": "Detailed explanation of why this confidence score was given, mentioning tone, assertiveness, hesitation, and overall presentation.",
            "overall_score": 75,
            "overall_explanation": "Summary of the overall performance and how the three scores combine to reflect the candidate's answer quality.",
            "ai_generated_probability": 15,
            "ai_detection_explanation": "Analysis of whether this answer appears to be AI-generated. Look for signs like overly formal language, perfect grammar, generic responses, lack of personal examples, or ChatGPT-like phrasing.",
            "authenticity_remarks": "Brief remark on answer authenticity (e.g., 'Appears genuine and personal' or 'Shows signs of AI assistance')",
            "strengths": ["strength 1", "strength 2", "strength 3"],
            "areas_for_improvement": ["area 1", "area 2", "area 3"],
            "feedback_summary": "A concise summary of the performance.",
            "suggestions": ["actionable suggestion 1", "actionable suggestion 2", "actionable suggestion 3"]
        }}
        """

        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            print(f"🔍 Raw AI Response (analysis): {text[:500]}...")
            
            text = re.sub(r"```(json)?", "", text).strip()
            text = text[text.find("{"):text.rfind("}")+1]
            
            analysis = json.loads(text)
            
            # Ensure all scores are integers and not zero
            analysis["fluency_score"] = max(int(analysis.get("fluency_score", 50)), 1)
            analysis["technical_score"] = max(int(analysis.get("technical_score", 50)), 1)
            analysis["confidence_score"] = max(int(analysis.get("confidence_score", 50)), 1)
            
            # Calculate overall score if not provided or if it's 0
            if "overall_score" not in analysis or analysis.get("overall_score", 0) == 0:
                analysis["overall_score"] = int((
                    analysis["fluency_score"] + 
                    analysis["technical_score"] + 
                    analysis["confidence_score"]
                ) / 3)
            else:
                analysis["overall_score"] = max(int(analysis["overall_score"]), 1)
            
            # Ensure AI detection fields exist
            if "ai_generated_probability" not in analysis:
                analysis["ai_generated_probability"] = 0
            if "ai_detection_explanation" not in analysis:
                analysis["ai_detection_explanation"] = "AI detection not performed."
            if "authenticity_remarks" not in analysis:
                analysis["authenticity_remarks"] = "Unable to determine authenticity."
            
            # Ensure arrays exist
            if not analysis.get("strengths"):
                analysis["strengths"] = ["Answer provided"]
            if not analysis.get("areas_for_improvement"):
                analysis["areas_for_improvement"] = ["Continue practicing"]
            if not analysis.get("suggestions"):
                analysis["suggestions"] = ["Keep improving your communication skills"]
            
            print(f"✅ Scores - Fluency: {analysis['fluency_score']}, Technical: {analysis['technical_score']}, Confidence: {analysis['confidence_score']}, Overall: {analysis['overall_score']}")
            
            return {
                "question_details": question_data,
                "analysis": analysis,
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except Exception as e:
            print(f"❌ Gemini analyze_answer failed: {e}")
            print(f"❌ Response text: {text if 'text' in locals() else 'No response'}")
            
            # Provide reasonable default scores instead of 0
            return {
                "question_details": question_data,
                "analysis": {
                    "fluency_score": 50,
                    "fluency_explanation": "Unable to fully analyze fluency due to a technical error. Please try again.",
                    "technical_score": 50,
                    "technical_explanation": "Unable to fully analyze technical accuracy due to a technical error. Please try again.",
                    "confidence_score": 50,
                    "confidence_explanation": "Unable to fully analyze confidence due to a technical error. Please try again.",
                    "overall_score": 50,
                    "overall_explanation": "AI analysis encountered an error. Your answer was received but couldn't be fully evaluated. Please try again.",
                    "ai_generated_probability": 0,
                    "ai_detection_explanation": "AI detection not performed due to error.",
                    "authenticity_remarks": "Unable to determine due to technical error.",
                    "strengths": ["Answer was submitted successfully"],
                    "areas_for_improvement": ["Please try submitting your answer again for full analysis."],
                    "feedback_summary": "Technical error occurred during analysis. Please try again.",
                    "suggestions": ["Resubmit your answer for complete evaluation."]
                },
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
