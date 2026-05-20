"""
CSV Data Loader Module
Loads and manages data from CSV files for resume and interview analysis
"""

import csv
import os
import random

class CSVDataLoader:
    """Load and manage CSV data for resume and interview analysis"""
    
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        self.resume_dataset = []
        self.interview_questions = []
        self.software_questions = []
        
        self.load_all_data()
    
    def load_all_data(self):
        """Load all CSV files"""
        self.load_resume_dataset()
        self.load_interview_questions()
        self.load_software_questions()
    
    def load_resume_dataset(self):
        """Load UpdatedResumeDataSet.csv"""
        csv_path = os.path.join(self.data_dir, 'UpdatedResumeDataSet.csv')
        try:
            if os.path.exists(csv_path):
                with open(csv_path, 'r', encoding='utf-8', errors='ignore') as f:
                    reader = csv.DictReader(f)
                    self.resume_dataset = [row for row in reader]
                print(f"Loaded {len(self.resume_dataset)} resume samples")
        except Exception as e:
            print(f"Error loading resume dataset: {e}")
            self.resume_dataset = []
    
    def load_interview_questions(self):
        """Load interview.csv"""
        csv_path = os.path.join(self.data_dir, 'interview.csv')
        try:
            if os.path.exists(csv_path):
                # Try UTF-8 first, then fall back to latin-1
                encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
                for encoding in encodings:
                    try:
                        with open(csv_path, 'r', encoding=encoding) as f:
                            reader = csv.DictReader(f)
                            self.interview_questions = [row for row in reader]
                        print(f"Loaded {len(self.interview_questions)} interview questions using {encoding}")
                        break
                    except UnicodeDecodeError:
                        continue
        except Exception as e:
            print(f"Error loading interview questions: {e}")
            self.interview_questions = []
    
    def load_software_questions(self):
        """Load Software Questions.csv"""
        csv_path = os.path.join(self.data_dir, 'Software Questions.csv')
        try:
            if os.path.exists(csv_path):
                # Try UTF-8 first, then fall back to latin-1
                encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
                for encoding in encodings:
                    try:
                        with open(csv_path, 'r', encoding=encoding) as f:
                            reader = csv.DictReader(f)
                            self.software_questions = [row for row in reader]
                        print(f"Loaded {len(self.software_questions)} software questions using {encoding}")
                        break
                    except UnicodeDecodeError:
                        continue
        except Exception as e:
            print(f"Error loading software questions: {e}")
            self.software_questions = []
    
    def get_resume_by_category(self, category):
        """Get resume samples for a specific category"""
        matching_resumes = [
            r for r in self.resume_dataset 
            if r.get('Category', '').lower() == category.lower()
        ]
        return matching_resumes
    
    def get_all_resume_categories(self):
        """Get list of all resume categories"""
        categories = list(set([
            r.get('Category', 'Unknown') 
            for r in self.resume_dataset
        ]))
        return sorted(categories)
    
    def match_resume_to_category(self, resume_text):
        """Match a resume to the best category from dataset"""
        resume_lower = resume_text.lower()
        category_scores = {}
        
        for category in self.get_all_resume_categories():
            category_resumes = self.get_resume_by_category(category)
            
            # Calculate match score based on keyword overlap
            score = 0
            for sample_resume in category_resumes[:3]:  # Check top 3 samples
                resume_content = sample_resume.get('Resume', '').lower()
                # Simple keyword matching
                common_words = set(resume_lower.split()) & set(resume_content.split())
                score += len([w for w in common_words if len(w) > 4])  # Only significant words
            
            category_scores[category] = score
        
        # Return top category
        if category_scores:
            best_category = max(category_scores, key=category_scores.get)
            confidence = min(category_scores[best_category] / 10, 100)  # Normalize to %
            return {
                'category': best_category,
                'confidence': round(confidence, 1),
                'all_scores': category_scores
            }
        
        return {
            'category': 'General Software Development',
            'confidence': 50.0,
            'all_scores': {}
        }
    
    def get_question_by_category(self, category='General Programming', difficulty='Medium'):
        """Get a question from either dataset by category and difficulty"""
        # Combine both question datasets
        all_questions = self.interview_questions + self.software_questions
        
        matching = [
            q for q in all_questions
            if q.get('Category', '').lower() == category.lower()
            and q.get('Difficulty', '').lower() == difficulty.lower()
        ]
        
        if not matching:
            # Fallback to category only
            matching = [
                q for q in all_questions
                if q.get('Category', '').lower() == category.lower()
            ]
        
        if matching:
            question = random.choice(matching)
            return {
                'question': question.get('Question', ''),
                'answer': question.get('Answer', ''),
                'category': question.get('Category', category),
                'difficulty': question.get('Difficulty', difficulty),
                'number': question.get('Question Number', '')
            }
        
        # Ultimate fallback
        return {
            'question': 'Tell me about your experience with software development.',
            'answer': 'Discuss your technical background, projects, and problem-solving approach.',
            'category': category,
            'difficulty': difficulty,
            'number': '0'
        }
    
    def get_all_question_categories(self):
        """Get list of all question categories"""
        all_questions = self.interview_questions + self.software_questions
        categories = list(set([
            q.get('Category', 'Unknown')
            for q in all_questions
        ]))
        return sorted(categories)
    
    def get_questions_count_by_category(self):
        """Get count of questions per category"""
        all_questions = self.interview_questions + self.software_questions
        category_counts = {}
        
        for q in all_questions:
            category = q.get('Category', 'Unknown')
            category_counts[category] = category_counts.get(category, 0) + 1
        
        return category_counts

# Create global instance
csv_loader = CSVDataLoader()
