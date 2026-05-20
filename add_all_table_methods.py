# This file contains all table generation methods to be added to the converter
# Copy these methods into convert_project_report_to_docx.py after add_table_3_2

def add_table_3_3(self):
    """Add Table 3.3: Hardware Specifications"""
    p = self.doc.add_paragraph('Table 3.3: Hardware Specifications')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].bold = True
    
    data = [
        ['Component', 'Development', 'Production Server', 'Client'],
        ['Processor', 'Intel Core i5+', 'Multi-core (4+ cores)', 'Any modern'],
        ['RAM', '8-16 GB', '16-32 GB', '2 GB min'],
        ['Storage', '256 GB SSD', '500 GB SSD', '100 MB free'],
        ['Network', 'Broadband', 'High-speed redundant', '1 Mbps min'],
        ['Bandwidth', '10 Mbps', '100 Mbps min', '1 Mbps'],
        ['Graphics', 'Integrated', 'Not required', 'Any'],
        ['Display', '1920x1080', 'N/A', '1024x768 min'],
        ['OS', 'Win/Mac/Linux', 'Linux (Ubuntu 20.04+)', 'Any with browser'],
    ]
    
    table = self.doc.add_table(rows=len(data), cols=4)
    table.style = 'Light Grid Accent 1'
    
    for i, row_data in enumerate(data):
        row = table.rows[i]
        for j, cell_data in enumerate(row_data):
            row.cells[j].text = cell_data
            if i == 0:
                row.cells[j].paragraphs[0].runs[0].bold = True
    
    self.doc.add_paragraph()

def add_table_3_4(self):
    """Add Table 3.4: Software Requirements"""
    p = self.doc.add_paragraph('Table 3.4: Software Requirements')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].bold = True
    
    data = [
        ['Category', 'Software/Library', 'Version', 'Purpose'],
        ['Language', 'Python', '3.8+', 'Backend development'],
        ['Framework', 'Flask', '2.3.0', 'Web application'],
        ['Database', 'SQLite', '3.x', 'Development DB'],
        ['AI/ML', 'Google Generative AI', 'Latest', 'Gemini 2.5 Flash'],
        ['PDF', 'PyPDF2', '3.0.0', 'PDF extraction'],
        ['DOCX', 'python-docx', '0.8.11', 'DOCX handling'],
        ['Text Analysis', 'textstat', '0.7.3', 'Readability metrics'],
        ['PDF Gen', 'ReportLab', '4.0.4', 'PDF reports'],
        ['Security', 'bcrypt', '4.0.1', 'Password hashing'],
        ['Environment', 'python-dotenv', '1.0.0', 'Env variables'],
        ['Frontend', 'Bootstrap', '5.3.0', 'Responsive UI'],
        ['JavaScript', 'jQuery', '3.6.0', 'DOM manipulation'],
        ['Notifications', 'SweetAlert2', '11.0.0', 'User alerts'],
        ['Version Control', 'Git', '2.40+', 'Source control'],
        ['IDE', 'VS Code', 'Latest', 'Development'],
        ['API Testing', 'Postman', 'Latest', 'API testing'],
        ['Web Server', 'Nginx/Apache', 'Latest', 'Production'],
        ['WSGI', 'Gunicorn', 'Latest', 'App server'],
    ]
    
    table = self.doc.add_table(rows=len(data), cols=4)
    table.style = 'Light Grid Accent 1'
    
    for i, row_data in enumerate(data):
        row = table.rows[i]
        for j, cell_data in enumerate(row_data):
            row.cells[j].text = cell_data
            if i == 0:
                row.cells[j].paragraphs[0].runs[0].bold = True
    
    self.doc.add_paragraph()

def add_table_4_1(self):
    """Add Table 4.1: Database Tables Description"""
    p = self.doc.add_paragraph('Table 4.1: Database Tables Description')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].bold = True
    
    data = [
        ['Table Name', 'Primary Key', 'Foreign Keys', 'Description', 'Key Fields'],
        ['users', 'id', 'None', 'User account information', 'email, password_hash, role'],
        ['user_profiles', 'id', 'user_id', 'Detailed user profiles', 'name, title, skills, interests'],
        ['user_activities', 'id', 'user_id', 'Activity tracking', 'activity_type, title, created_at'],
        ['job_recommendations', 'id', 'user_id', 'Job recommendations', 'role, match_percentage'],
        ['resume_analyses', 'id', 'user_id', 'Resume analysis results', 'filename, overall_score'],
        ['interview_sessions', 'id', 'user_id', 'Interview practice', 'role, difficulty, scores'],
        ['career_predictions', 'id', 'user_id', 'Career predictions', 'predicted_path, timeline'],
        ['industry_trends', 'id', 'None', 'Industry trend data', 'industry, trending_skills'],
    ]
    
    table = self.doc.add_table(rows=len(data), cols=5)
    table.style = 'Light Grid Accent 1'
    
    for i, row_data in enumerate(data):
        row = table.rows[i]
        for j, cell_data in enumerate(row_data):
            row.cells[j].text = cell_data
            if i == 0:
                row.cells[j].paragraphs[0].runs[0].bold = True
    
    self.doc.add_paragraph()

def add_table_4_2(self):
    """Add Table 4.2: API Endpoints Summary"""
    p = self.doc.add_paragraph('Table 4.2: API Endpoints Summary')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].bold = True
    
    data = [
        ['Endpoint', 'Method', 'Auth', 'Description', 'Request', 'Response'],
        ['/login', 'POST', 'No', 'User authentication', 'email, password', 'session token'],
        ['/signup', 'POST', 'No', 'User registration', 'email, password, name', 'success message'],
        ['/logout', 'GET', 'Yes', 'Session termination', 'None', 'redirect'],
        ['/api/analyze-resume', 'POST', 'Yes', 'Analyze resume', 'file', 'analysis JSON'],
        ['/api/resume-history', 'GET', 'Yes', 'Get history', 'None', 'analyses array'],
        ['/api/download-report', 'GET', 'Yes', 'Generate PDF', 'analysis_id', 'PDF file'],
        ['/api/interview-questions', 'POST', 'Yes', 'Generate questions', 'role, difficulty', '5 questions'],
        ['/api/interview-analyze', 'POST', 'Yes', 'Analyze answer', 'question, answer', 'feedback JSON'],
        ['/api/interview-analyze-all', 'POST', 'Yes', 'Analyze all', 'questions, answers', 'full feedback'],
        ['/api/interview-history', 'GET', 'Yes', 'Get history', 'None', 'sessions array'],
        ['/api/career-path', 'POST', 'Yes', 'Predict career', 'role, skills, goals', 'prediction'],
        ['/api/industry-trends', 'POST', 'Yes', 'Analyze trends', 'industry, location', 'trends data'],
        ['/api/culture-fit', 'POST', 'Yes', 'Assess fit', 'company, values', 'compatibility'],
        ['/api/rejection-insights', 'POST', 'Yes', 'Analyze rejections', 'rejections_data', 'insights'],
    ]
    
    table = self.doc.add_table(rows=len(data), cols=6)
    table.style = 'Light Grid Accent 1'
    
    for i, row_data in enumerate(data):
        row = table.rows[i]
        for j, cell_data in enumerate(row_data):
            row.cells[j].text = cell_data
            if i == 0:
                row.cells[j].paragraphs[0].runs[0].bold = True
    
    self.doc.add_paragraph()

# Continue with remaining tables...
print("Table methods 3.3, 3.4, 4.1, 4.2 ready to add")
print("Run the converter after adding these methods")
