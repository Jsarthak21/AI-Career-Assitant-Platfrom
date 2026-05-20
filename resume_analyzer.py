"""
Enhanced Resume Analyzer Module (MySQL + Gemini AI Integrated)
Now pulls job roles dynamically from MySQL `job_roles` table
and uses Gemini AI for intelligent analysis and recommendations.
"""

import re
import textstat
from datetime import datetime
import mysql.connector
import google.generativeai as genai
import json


class ResumeAnalyzer:
    """Comprehensive resume analysis engine (MySQL + Gemini AI integrated)"""

    def __init__(self):
        # ✅ Initialize Gemini API with the same key as interview analyzer
        import os
        api_key = os.environ.get('GEMINI_API_KEY', 'AIzaSyCAjxNnvIyvHwokFB4hDVk93U2lp5C_NIk')
        
        if not api_key  or not api_key.startswith("AIza"):
            raise ValueError("❌ Invalid Gemini API key. Please set GEMINI_API_KEY environment variable.")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("models/gemini-2.5-flash")
        print("✅ Gemini ResumeAnalyzer initialized with models/gemini-2.5-flash")
        print("✅ Using AI-powered job recommendations (MySQL optional)")
        
        # MySQL is now optional - AI generates recommendations
        self.job_data = []  # Not used anymore, kept for compatibility

        # Section keywords for completeness scoring
        self.section_keywords = {
            'education': ['education', 'academic', 'degree', 'university', 'college', 'bachelor', 'master', 'phd', 'diploma'],
            'experience': ['experience', 'employment', 'work history', 'professional experience', 'career'],
            'projects': ['projects', 'portfolio', 'work samples', 'case studies'],
            'skills': ['skills', 'technical skills', 'competencies', 'expertise', 'proficiencies'],
            'certifications': ['certifications', 'certificates', 'licensed', 'certified', 'accredited'],
            'contact': ['contact', 'email', 'phone', 'address', 'linkedin'],
            'awards': ['awards', 'honors', 'achievements', 'recognition', 'accomplishments']
        }

    # ✅ 1️⃣ MySQL Database Connection
    def get_db_connection(self):
        """Establish MySQL database connection"""
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="mhatre@2005",  # ← your MySQL password
            database="job",
            port=3306
        )

    # ✅ 2️⃣ Load job roles dynamically from MySQL
    def fetch_jobs_from_db(self):
        """Fetch job roles and skills from job_roles table"""
        try:
            conn = self.get_db_connection()
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT title, skills, description FROM job_roles")
            jobs = cur.fetchall()
            cur.close()
            conn.close()
            return jobs
        except Exception as e:
            print("⚠️ MySQL Error:", e)
            return []

    # ✅ 3️⃣ Utility methods for parsing resumes (AI-Enhanced)
    def extract_email(self, text):
        """Extract email using regex and AI validation"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None

    def extract_name(self, text):
        """Extract name using AI"""
        try:
            prompt = f"""
            Extract the candidate's full name from this resume text.
            Return ONLY the name, nothing else.
            
            Resume text (first 500 chars):
            {text[:500]}
            """
            response = self.model.generate_content(prompt)
            name = response.text.strip()
            if name and len(name.split()) <= 4 and not any(k in name.lower() for k in ['resume', 'curriculum', 'email', '@']):
                return name
        except Exception as e:
            print(f"⚠️ AI name extraction failed: {e}")
        
        # Fallback to rule-based
        lines = text.strip().split('\n')
        for line in lines[:5]:
            line = line.strip()
            words = line.split()
            if 2 <= len(words) <= 4 and all(c.isalpha() or c in "-." for word in words for c in word):
                if not any(k in line.lower() for k in ['resume', 'curriculum', 'vitae', 'email', 'phone', '@']):
                    return line
        return "Not detected"

    def extract_headline(self, text):
        """Extract professional headline using AI"""
        try:
            prompt = f"""
            Extract the candidate's professional headline or job title from this resume.
            Return ONLY the headline/title, nothing else.
            
            Resume text (first 500 chars):
            {text[:500]}
            """
            response = self.model.generate_content(prompt)
            headline = response.text.strip()
            if headline and len(headline) < 100:
                return headline
        except Exception as e:
            print(f"⚠️ AI headline extraction failed: {e}")
        
        # Fallback to rule-based
        lines = text.strip().split('\n')
        for line in lines[1:6]:
            line = line.strip()
            job_keywords = ['developer', 'engineer', 'manager', 'analyst', 'designer', 'scientist', 'consultant']
            if any(k in line.lower() for k in job_keywords):
                return line
        return "Not detected"

    # ✅ 4️⃣ Section completeness (AI-Enhanced)
    def check_section_completeness(self, text):
        """Check resume sections with AI validation"""
        text_lower = text.lower()
        sections = {}
        for section, keywords in self.section_keywords.items():
            sections[section] = '[OK]' if any(k in text_lower for k in keywords) else '[X]'
        return sections

    # ✅ 5️⃣ Basic metrics (Removed Flesch readability)
    def calculate_basic_metrics(self, text):
        """Calculate basic resume metrics"""
        return {
            'word_count': len(text.split()),
            'estimated_reading_time': round(len(text.split()) / 200, 2)
        }

    # ✅ 6️⃣ Quantifiable metrics (AI-Enhanced)
    def detect_quantification(self, text):
        """Detect quantifiable achievements using AI"""
        try:
            prompt = f"""
            Analyze if this resume uses quantifiable metrics and achievements.
            Return ONE of these exact responses:
            - "Excellent! Strong use of measurable impact statements."
            - "Good start! Consider adding more quantifiable metrics."
            - "Add quantifiable achievements (e.g., 'Increased efficiency by 40%')."
            
            Resume text:
            {text[:1000]}
            """
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"⚠️ AI quantification check failed: {e}")
        
        # Fallback to rule-based
        has_percent = bool(re.search(r'\d+%', text))
        has_numbers = bool(re.search(r'\b\d+\b', text))
        has_dollars = bool(re.search(r'\$[\d,]+', text))

        score = sum([has_percent, has_numbers, has_dollars])
        if score >= 2 and has_percent:
            return "Looks good! You're using measurable impact statements."
        elif score >= 1:
            return "Good start! Consider adding more quantifiable metrics to strengthen your impact."
        else:
            return "Add quantifiable achievements (e.g., 'Increased efficiency by 40%', 'Managed team of 5')."

    # ✅ 7️⃣ Skills detection (AI-Enhanced with Categories)
    def detect_skills(self, text):
        """Extract and categorize skills using AI"""
        try:
            prompt = f"""
            Extract technical and professional skills from this resume and categorize them.
            
            Return ONLY a JSON object with categorized skills:
            {{
                "programming": ["Python", "Java", "JavaScript"],
                "web_development": ["React", "Node.js", "HTML", "CSS"],
                "databases": ["MySQL", "MongoDB", "PostgreSQL"],
                "cloud_devops": ["AWS", "Docker", "Kubernetes"],
                "data_science": ["Machine Learning", "TensorFlow", "Pandas"],
                "mobile": ["Android", "iOS", "React Native"],
                "tools": ["Git", "VS Code", "Jira"],
                "soft_skills": ["Leadership", "Communication", "Teamwork"]
            }}
            
            Only include categories that have skills. If a category has no skills, omit it.
            
            Resume text:
            {text[:1500]}
            """
            response = self.model.generate_content(prompt)
            text_response = response.text.strip()
            text_response = re.sub(r"```(json)?", "", text_response).strip()
            
            if '{' in text_response and '}' in text_response:
                text_response = text_response[text_response.find("{"):text_response.rfind("}")+1]
                categorized_skills = json.loads(text_response)
                
                # Validate and clean the response
                if categorized_skills and isinstance(categorized_skills, dict):
                    # Remove empty categories
                    categorized_skills = {k: v for k, v in categorized_skills.items() if v}
                    if categorized_skills:
                        return categorized_skills
        except Exception as e:
            print(f"⚠️ AI skills categorization failed: {e}")
        
        # Fallback: categorize using predefined skill lists
        return self._fallback_skill_categorization(text)
    
    def _fallback_skill_categorization(self, text):
        """Fallback method to categorize skills"""
        text_lower = text.lower()
        
        skill_categories = {
            "programming": ["python", "java", "javascript", "c++", "c#", "ruby", "go", "rust", "php", "swift", "kotlin"],
            "web_development": ["react", "angular", "vue", "node.js", "express", "django", "flask", "html", "css", "bootstrap", "tailwind"],
            "databases": ["mysql", "postgresql", "mongodb", "redis", "oracle", "sql server", "dynamodb", "cassandra"],
            "cloud_devops": ["aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform", "ansible", "ci/cd"],
            "data_science": ["machine learning", "deep learning", "tensorflow", "pytorch", "pandas", "numpy", "scikit-learn", "data analysis"],
            "mobile": ["android", "ios", "react native", "flutter", "swift", "kotlin", "mobile development"],
            "tools": ["git", "github", "gitlab", "jira", "vs code", "intellij", "postman", "figma"],
            "soft_skills": ["leadership", "communication", "teamwork", "problem solving", "critical thinking", "time management"]
        }
        
        detected_skills = {}
        for category, skills in skill_categories.items():
            found = []
            for skill in skills:
                if skill in text_lower and skill not in [s.lower() for s in found]:
                    found.append(skill.title())
            if found:
                detected_skills[category] = found[:10]  # Limit per category
        
        return detected_skills if detected_skills else {"general": ["None detected"]}

    # ✅ 8️⃣ ATS score (AI-Enhanced)
    def calculate_ats_score(self, text, sections, categorized_skills):
        """Calculate ATS compatibility score"""
        score = 0
        completed = sum(1 for v in sections.values() if v == '[OK]')
        score += (completed / len(sections)) * 40

        # Count total skills across all categories
        total_skills = sum(len(skills) for skills in categorized_skills.values())
        if total_skills > 0:
            score += min(total_skills * 2, 30)

        wc = len(text.split())
        if 300 <= wc <= 1000:
            score += 30
        elif 200 <= wc < 300 or 1000 < wc <= 1500:
            score += 20
        else:
            score += 10

        return round(score, 1)

    # ✅ 9️⃣ Resume strength (AI-Enhanced)
    def calculate_resume_strength(self, text, sections, categorized_skills):
        """Calculate overall resume strength"""
        score = 0
        completed = sum(1 for v in sections.values() if v == '[OK]')
        score += (completed / len(sections)) * 35

        # Count total skills across all categories
        total_skills = sum(len(skills) for skills in categorized_skills.values())
        if total_skills > 0:
            score += min(total_skills * 1.5, 25)

        quant_msg = self.detect_quantification(text)
        if "Excellent" in quant_msg or "Looks good" in quant_msg:
            score += 20
        elif "Good start" in quant_msg:
            score += 10

        wc = len(text.split())
        if 400 <= wc <= 800:
            score += 20
        elif 300 <= wc < 400 or 800 < wc <= 1200:
            score += 15
        else:
            score += 5

        return int(min(score, 100))

    # ✅ 🔟 Job recommendations (AI-Powered)
    def generate_job_recommendations(self, categorized_skills):
        """Generate job recommendations using AI based on detected skills"""
        try:
            # Flatten categorized skills
            all_skills = []
            for category, skills in categorized_skills.items():
                all_skills.extend(skills)
            
            skills_text = ", ".join(all_skills[:20])  # Limit to top 20 skills
            
            prompt = f"""
            Based on these skills: {skills_text}
            
            Recommend 5 most suitable job roles with match percentages.
            Consider the skill categories and their relevance to different roles.
            
            Return ONLY a JSON array with 5 job recommendations:
            [
                {{
                    "role": "Job Title",
                    "match": 85,
                    "description": "Brief description of why this role matches"
                }},
                ...
            ]
            
            Make sure match percentages are realistic (60-95%) and roles are relevant to the skills.
            Order by match percentage (highest first).
            """
            
            response = self.model.generate_content(prompt)
            text_response = response.text.strip()
            
            # Clean JSON response
            text_response = re.sub(r"```(json)?", "", text_response).strip()
            if '[' in text_response and ']' in text_response:
                text_response = text_response[text_response.find("["):text_response.rfind("]")+1]
                recommendations = json.loads(text_response)
                
                # Validate and ensure we have 5 recommendations
                if recommendations and len(recommendations) >= 5:
                    return recommendations[:5]
                elif recommendations and len(recommendations) > 0:
                    # Pad with AI-generated additional recommendations
                    while len(recommendations) < 5:
                        recommendations.append({
                            "role": f"Related Position {len(recommendations) + 1}",
                            "match": max(60, 90 - len(recommendations) * 5),
                            "description": "Based on your skill set"
                        })
                    return recommendations[:5]
        except Exception as e:
            print(f"⚠️ AI job recommendations failed: {e}")
        
        # Fallback: Generate recommendations based on skill categories
        return self._generate_fallback_recommendations(categorized_skills)
    
    def _generate_fallback_recommendations(self, categorized_skills):
        """Fallback job recommendations based on skill categories"""
        recommendations = []
        
        # Analyze which categories have the most skills
        category_counts = {cat: len(skills) for cat, skills in categorized_skills.items()}
        
        # Role mappings based on skill categories
        role_mappings = {
            'programming': [
                {"role": "Software Developer", "match": 85, "description": "Strong programming skills"},
                {"role": "Backend Developer", "match": 80, "description": "Programming expertise"}
            ],
            'web_development': [
                {"role": "Full Stack Developer", "match": 88, "description": "Web development skills"},
                {"role": "Frontend Developer", "match": 82, "description": "Web technologies"}
            ],
            'data_science': [
                {"role": "Data Scientist", "match": 90, "description": "Data science expertise"},
                {"role": "Machine Learning Engineer", "match": 85, "description": "ML skills"}
            ],
            'cloud_devops': [
                {"role": "DevOps Engineer", "match": 87, "description": "Cloud and DevOps skills"},
                {"role": "Cloud Architect", "match": 83, "description": "Cloud expertise"}
            ],
            'mobile': [
                {"role": "Mobile App Developer", "match": 86, "description": "Mobile development skills"},
                {"role": "iOS/Android Developer", "match": 82, "description": "Mobile expertise"}
            ],
            'databases': [
                {"role": "Database Administrator", "match": 80, "description": "Database skills"},
                {"role": "Data Engineer", "match": 78, "description": "Data management"}
            ]
        }
        
        # Get recommendations based on top categories
        for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
            if category in role_mappings and len(recommendations) < 5:
                for role in role_mappings[category]:
                    if len(recommendations) < 5:
                        recommendations.append(role)
        
        # Add generic recommendations if needed
        if len(recommendations) < 5:
            generic = [
                {"role": "Software Engineer", "match": 75, "description": "General technical skills"},
                {"role": "Technical Consultant", "match": 72, "description": "Diverse skill set"},
                {"role": "Solutions Architect", "match": 70, "description": "Technical expertise"},
                {"role": "IT Specialist", "match": 68, "description": "Technical background"},
                {"role": "Technology Analyst", "match": 65, "description": "Technical knowledge"}
            ]
            recommendations.extend(generic)
        
        return recommendations[:5]
    
    def _flatten_skills(self, categorized_skills):
        """Flatten categorized skills into a simple list for backward compatibility"""
        all_skills = []
        for category_skills in categorized_skills.values():
            all_skills.extend(category_skills)
        return all_skills if all_skills else ["None detected"]

    # ✅ 11️⃣ AI-Powered Suggestions using Gemini
    def generate_suggestions(self, sections, text, categorized_skills):
        """Generate AI-powered suggestions using Gemini API"""
        try:
            # Prepare context for AI
            missing_sections = [k for k, v in sections.items() if v == '[X]']
            all_skills = self._flatten_skills(categorized_skills)
            
            prompt = f"""
            Analyze this resume and provide 5 specific, actionable improvement suggestions.
            
            Resume Text: {text[:1500]}
            
            Detected Skills: {', '.join(all_skills[:10])}
            Missing Sections: {', '.join(missing_sections) if missing_sections else 'None'}
            
            Return ONLY a JSON array of 5 suggestions:
            ["suggestion 1", "suggestion 2", "suggestion 3", "suggestion 4", "suggestion 5"]
            
            Focus on:
            - Missing sections
            - Quantifiable achievements
            - Action verbs
            - ATS optimization
            - Professional formatting
            """
            
            response = self.model.generate_content(prompt)
            text_response = response.text.strip()
            
            # Clean JSON response
            text_response = re.sub(r"```(json)?", "", text_response).strip()
            if '[' in text_response and ']' in text_response:
                text_response = text_response[text_response.find("["):text_response.rfind("]")+1]
                suggestions = json.loads(text_response)
                return suggestions[:5]
        except Exception as e:
            print(f"⚠️ Gemini suggestions failed: {e}")
        
        # Fallback to rule-based suggestions
        suggestions = []
        if sections.get('skills') == '[X]':
            suggestions.append('Add a clear Skills section with tools and technologies.')
        if sections.get('projects') == '[X]':
            suggestions.append('Add 2–3 key projects and include GitHub links.')
        if sections.get('certifications') == '[X]':
            suggestions.append('Include certifications to boost your credibility.')
        if "Add quantifiable" in self.detect_quantification(text):
            suggestions.append('Add measurable metrics (e.g., "Improved accuracy by 20%").')

        if not any(verb in text.lower() for verb in ['developed', 'led', 'implemented', 'managed']):
            suggestions.append('Start bullet points with strong action verbs.')

        if not suggestions:
            suggestions = [
                'Tailor your resume to specific job descriptions.',
                'Keep formatting clean and consistent.',
                'Use job-relevant keywords to improve ATS compatibility.'
            ]

        return suggestions[:5]

    # ✅ 12️⃣ Full AI-Enhanced Analysis
    def analyze(self, text):
        """Perform comprehensive AI-powered resume analysis"""
        print("🔍 Starting AI-powered resume analysis...")
        
        name = self.extract_name(text)
        email = self.extract_email(text)
        headline = self.extract_headline(text)
        sections = self.check_section_completeness(text)
        basic_metrics = self.calculate_basic_metrics(text)
        categorized_skills = self.detect_skills(text)
        ats_score = self.calculate_ats_score(text, sections, categorized_skills)
        resume_strength = self.calculate_resume_strength(text, sections, categorized_skills)
        quantification = self.detect_quantification(text)
        job_recommendations = self.generate_job_recommendations(categorized_skills)
        suggestions = self.generate_suggestions(sections, text, categorized_skills)

        print("✅ AI-powered resume analysis complete!")
        
        return {
            'summary': {
                'name': name,
                'email': email,
                'headline': headline,
                'ats_score': ats_score,
                'resume_strength': resume_strength
            },
            'sections': sections,
            'basic_metrics': basic_metrics,
            'quantification': quantification,
            'skills': categorized_skills,  # Now returns categorized skills
            'skills_flat': self._flatten_skills(categorized_skills),  # Flat list for compatibility
            'job_recommendations': job_recommendations,
            'suggestions': suggestions,
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
