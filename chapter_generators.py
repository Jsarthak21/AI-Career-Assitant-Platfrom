# Additional chapter generation methods for the converter

def generate_chapter_4(self):
    """Generate Chapter 4: System Design"""
    self.doc.add_page_break()
    self.doc.add_paragraph('CHAPTER 4: SYSTEM DESIGN', style='CustomTitle')
    self.doc.add_paragraph()
    
    # 4.1 System Architecture
    self.doc.add_paragraph('4.1 System Architecture', style='CustomHeading1')
    arch_text = """The AI Career Assistant follows a three-tier architecture pattern, separating presentation, application logic, and data management into distinct layers. This design promotes modularity, maintainability, and scalability.

**Presentation Layer:**
The frontend is built with HTML5, CSS3, and JavaScript, providing an intuitive user interface. Bootstrap 5 ensures responsive design across devices. AJAX enables asynchronous communication with the backend, creating a smooth user experience without page reloads.

**Application Layer:**
The Flask framework handles HTTP requests, routing, and business logic. This layer includes:
- Authentication and authorization modules
- Resume analysis engine
- Interview coach system
- Advanced feature implementations
- AI integration layer
- File processing utilities

**Data Layer:**
SQLite database stores user information, analysis history, and session data. The schema is designed for efficient queries and easy migration to production databases like PostgreSQL.

**AI Integration:**
Google Gemini 2.5 Flash API provides natural language processing, content generation, and intelligent analysis capabilities. A dedicated integration module handles API communication, error handling, and response processing.

[INSERT FIGURE 4.1: System Architecture Diagram]"""
    
    self.doc.add_paragraph(arch_text, style='CustomBody')
    self.doc.add_paragraph()
    
    # 4.2 Database Schema Design
    self.doc.add_paragraph('4.2 Database Schema Design', style='CustomHeading1')
    db_text = """The database schema consists of four main tables:

**users Table:**
- id (INTEGER, PRIMARY KEY)
- email (TEXT, UNIQUE, NOT NULL)
- password_hash (TEXT, NOT NULL)
- name (TEXT)
- phone (TEXT)
- role (TEXT)
- department (TEXT)
- created_at (TIMESTAMP)

**user_profiles Table:**
- id (INTEGER, PRIMARY KEY)
- user_id (INTEGER, FOREIGN KEY)
- name (TEXT)
- title (TEXT)
- location (TEXT)
- bio (TEXT)
- skills (TEXT, JSON format)
- interests (TEXT, JSON format)
- resume_score (INTEGER)
- interview_score (INTEGER)

**user_activities Table:**
- id (INTEGER, PRIMARY KEY)
- user_id (INTEGER, FOREIGN KEY)
- activity_type (TEXT)
- title (TEXT)
- description (TEXT)
- icon (TEXT)
- color (TEXT)
- created_at (TIMESTAMP)

**job_recommendations Table:**
- id (INTEGER, PRIMARY KEY)
- user_id (INTEGER, FOREIGN KEY)
- role (TEXT)
- match_percentage (INTEGER)
- category (TEXT)
- created_at (TIMESTAMP)

[INSERT FIGURE 4.3: Database Schema (ER Diagram)]"""
    
    self.doc.add_paragraph(db_text, style='CustomBody')
    self.doc.add_paragraph()
    
    # Continue with other sections...
    sections = [
        ("4.3 User Interface Design", """The user interface is designed with user experience as the top priority. Key design principles include:

**Dashboard:**
A centralized hub displaying user statistics, recent activities, and quick access to all features. Visual cards with gradient backgrounds and icons make navigation intuitive.

**Resume Analyzer Interface:**
Simple file upload with drag-and-drop support. Results displayed in organized sections with visual indicators (scores, progress bars, charts). Downloadable PDF reports for offline reference.

**Interview Coach Interface:**
Step-by-step workflow: role selection → question generation → answer submission → feedback display. Clean, distraction-free interface during practice sessions.

**Responsive Design:**
Mobile-first approach ensuring functionality on all screen sizes. Flexible layouts, touch-friendly controls, and optimized performance for mobile devices.

**Color Scheme:**
Professional gradient backgrounds (purple to blue) creating modern, engaging appearance. Consistent color coding for different features and status indicators.

[INSERT FIGURE 4.4: User Interface Wireframes]
[INSERT FIGURE 4.5: Dashboard Design]"""),
        
        ("4.4 AI Model Integration", """Google Gemini 2.5 Flash integration provides the intelligence behind our platform:

**Configuration Management:**
Centralized config module manages API keys, model settings, and generation parameters. Environment variables ensure security and flexibility across deployment environments.

**Prompt Engineering:**
Carefully crafted prompts guide the AI to generate appropriate responses:
- Resume analysis prompts include context about ATS requirements and best practices
- Interview question prompts specify role, difficulty, and question types
- Answer evaluation prompts define assessment criteria and feedback format

**Response Processing:**
Structured parsing of AI responses ensures consistent output format. Error handling manages API failures, rate limits, and invalid responses gracefully.

**Safety and Content Filtering:**
Built-in safety settings prevent inappropriate content generation. Content filtering ensures professional, relevant outputs.

[INSERT FIGURE 4.6: AI Model Integration Architecture]"""),
        
        ("4.5 Security Design", """Security is implemented at multiple levels:

**Authentication:**
- Password hashing using bcrypt with salt
- Secure session management with encrypted cookies
- Session timeout after inactivity
- Password strength requirements

**Input Validation:**
- Server-side validation for all user inputs
- Sanitization to prevent SQL injection
- XSS protection through output encoding
- File upload restrictions (type, size, content)

**Data Protection:**
- HTTPS encryption for data in transit
- Secure storage of sensitive information
- Regular security audits
- Compliance with data protection regulations

**Access Control:**
- Role-based permissions (Student, TP Officer, Admin)
- Resource-level authorization checks
- Audit logging for sensitive operations

[INSERT FIGURE 4.7: Security Architecture]"""),
        
        ("4.6 API Design", """RESTful API endpoints provide programmatic access to system functionality:

**Authentication Endpoints:**
- POST /login - User authentication
- POST /signup - New user registration
- GET /logout - Session termination

**Resume Analysis Endpoints:**
- POST /api/analyze-resume - Upload and analyze resume
- GET /api/resume-history - Retrieve analysis history
- GET /api/download-report - Generate PDF report

**Interview Coach Endpoints:**
- POST /api/interview-questions - Generate questions
- POST /api/interview-analyze - Evaluate single answer
- POST /api/interview-analyze-all - Evaluate all answers
- GET /api/interview-history - Retrieve practice history

**Advanced Feature Endpoints:**
- POST /api/career-path - Predict career trajectory
- POST /api/industry-trends - Analyze market trends
- POST /api/culture-fit - Assess company compatibility
- POST /api/rejection-insights - Analyze rejection patterns

All endpoints return JSON responses with consistent structure including status, data, and error messages.

[INSERT FIGURE 4.8: API Endpoint Structure]""")
    ]
    
    for title, content in sections:
        self.doc.add_paragraph(title, style='CustomHeading1')
        self.doc.add_paragraph(content, style='CustomBody')
        self.doc.add_paragraph()


def generate_chapter_5(self):
    """Generate Chapter 5: Implementation"""
    self.doc.add_page_break()
    self.doc.add_paragraph('CHAPTER 5: IMPLEMENTATION', style='CustomTitle')
    self.doc.add_paragraph()
    
    sections = [
        ("5.1 Development Environment Setup", """The development environment was configured to support efficient Python web development:

**Python Environment:**
Python 3.8 installed with pip package manager. Virtual environment created using venv to isolate project dependencies. All required packages installed via requirements.txt for reproducibility.

**IDE Configuration:**
Visual Studio Code configured with Python extension, linting (pylint), formatting (black), and debugging support. Git integration enabled for version control.

**Project Structure:**
```
JOB/
├── main.py                 # Main application file
├── config.py               # Configuration management
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── templates/              # HTML templates
├── static/                 # CSS, JS, images
├── resume_analyzer.py      # Resume analysis module
├── interview_analyzer.py   # Interview coach module
├── career_predictor.py     # Career prediction
└── [other modules]
```

**Database Initialization:**
SQLite database created with schema defined in SQL scripts. Initial tables created for users, profiles, activities, and recommendations.

[INSERT FIGURE 5.1: Development Environment Setup]"""),
        
        ("5.2 User Authentication Module", """Secure authentication implemented using Flask sessions and bcrypt:

**Registration Process:**
1. User submits registration form with email, password, name, and role
2. Server validates input (email format, password strength)
3. Check for existing email in database
4. Hash password using bcrypt with salt
5. Create user record in database
6. Initialize user profile
7. Create session and redirect to dashboard

**Login Process:**
1. User submits credentials
2. Query database for user by email
3. Verify password hash using bcrypt
4. Create secure session with user ID and role
5. Redirect to appropriate dashboard based on role

**Session Management:**
Sessions stored server-side with encrypted cookies. Session timeout after 30 minutes of inactivity. Logout clears session data and redirects to login page.

**Password Security:**
Bcrypt hashing with automatic salt generation. Minimum password requirements: 8 characters, mix of letters and numbers. Password reset functionality with email verification (planned).

[INSERT FIGURE 5.2: Authentication Flow Diagram]"""),
        
        ("5.3 Resume Analyzer Implementation", """The resume analyzer is the core feature, implementing sophisticated text analysis:

**File Upload Handling:**
Flask file upload with validation for file type (PDF, DOCX, TXT) and size (max 5MB). Files temporarily saved for processing then deleted after analysis.

**Text Extraction:**
- PDF: PyPDF2 library extracts text from all pages
- DOCX: python-docx reads paragraphs and tables
- TXT: Direct file reading with encoding detection

**Text Preprocessing:**
Clean extracted text by removing special characters, normalizing whitespace, fixing encoding issues, and standardizing format.

**Analysis Components:**

1. **Section Detection:**
Identify resume sections (Contact, Summary, Experience, Education, Skills) using keyword matching and pattern recognition.

2. **Readability Scoring:**
Calculate Flesch-Kincaid Grade Level and Gunning Fog Index using textstat library. Scores indicate reading difficulty and suggest improvements.

3. **Skills Extraction:**
Maintain comprehensive skills database (200+ technical skills). Use keyword matching with context awareness. Categorize skills (Programming, Frameworks, Tools, Soft Skills).

4. **ATS Compatibility:**
Check for ATS-friendly formatting, standard section headings, appropriate file format, keyword optimization, and absence of problematic elements (tables, images, headers/footers).

5. **AI Recommendations:**
Send resume text to Gemini API with structured prompt. Request specific, actionable improvements. Parse AI response into categorized recommendations.

**Results Compilation:**
Aggregate all analysis results into structured JSON. Calculate overall score (0-100) based on weighted metrics. Generate visual representations (charts, progress bars).

[INSERT FIGURE 5.3: Resume Analysis Workflow]
[INSERT FIGURE 5.4: Text Extraction Pipeline]"""),
        
        ("5.4 Interview Coach Implementation", """The interview coach simulates realistic interview scenarios:

**Question Generation:**
1. User selects role category (Software Engineer, Data Scientist, etc.)
2. Choose difficulty level (Easy, Medium, Hard)
3. Construct AI prompt with role, difficulty, and requirements
4. Request 5 diverse questions (technical, behavioral, situational)
5. Parse AI response into structured question objects
6. Store questions in session for answer evaluation

**Answer Collection:**
Display questions one at a time or all together. Text area for each answer with character count. Save answers locally before submission. Submit all answers together for comprehensive analysis.

**Answer Evaluation:**
For each answer:
1. Send question and answer to Gemini API
2. Request evaluation on multiple dimensions:
   - Fluency and articulation
   - Technical accuracy
   - Confidence level
   - STAR method adherence
   - Completeness
3. Parse AI feedback into structured format
4. Calculate numerical scores (0-10 scale)

**Feedback Generation:**
Compile individual question feedback. Calculate overall performance score. Identify strengths and weaknesses. Generate specific improvement recommendations. Provide example answers for reference.

**Progress Tracking:**
Store interview sessions in database. Track performance over time. Identify improvement trends. Suggest focus areas for practice.

[INSERT FIGURE 5.5: Interview Coach Process Flow]
[INSERT FIGURE 5.6: Question Generation Flow]"""),
        
        ("5.5 Advanced Features Implementation", """Eight advanced features extend platform capabilities:

**Career Path Predictor:**
Analyzes current skills and experience to forecast 3-5 year career trajectory. Provides salary projections, required skills, and personalized roadmap.

**Industry Trends Analyzer:**
Delivers insights on market demands, emerging skills, salary trends, and job market dynamics across industries.

**Rejection Insights:**
Helps users learn from rejections by identifying patterns, analyzing weaknesses, and providing targeted improvement strategies.

**Culture Fit Analyzer:**
Evaluates compatibility between candidates and companies based on work values, preferences, and organizational culture.

**Emotion & Confidence Analysis:**
Analyzes text responses to assess emotional tone and confidence level, providing feedback on communication style.

**Salary Negotiation Simulator:**
Simulates negotiation scenarios with AI playing employer role. Provides feedback on negotiation tactics and outcomes.

**Peer Interview Matching:**
Connects users for peer-to-peer mock interviews. Matching based on roles, experience levels, and availability.

**AI Interview Buddy:**
Real-time assistance during interviews. Suggests talking points, provides confidence boosters, and offers quick tips.

Each feature follows similar implementation pattern: user input → AI processing → structured output → actionable insights.

[INSERT FIGURE 5.7: Advanced Features Architecture]"""),
        
        ("5.6 Frontend Implementation", """The frontend provides intuitive, responsive user interface:

**HTML Structure:**
Semantic HTML5 with proper document structure. Template inheritance using Jinja2. Modular components for reusability.

**CSS Styling:**
Bootstrap 5 for responsive grid and components. Custom CSS for branding and unique elements. Gradient backgrounds and modern design aesthetics. CSS animations for smooth transitions.

**JavaScript Functionality:**
jQuery for DOM manipulation and AJAX calls. Form validation before submission. Dynamic content updates without page reloads. SweetAlert2 for beautiful notifications. Chart.js for data visualization.

**Responsive Design:**
Mobile-first approach with breakpoints for tablets and desktops. Touch-friendly controls and appropriate sizing. Optimized images and lazy loading. Performance optimization for mobile networks.

**User Experience:**
Clear navigation with breadcrumbs. Loading indicators for async operations. Helpful error messages and guidance. Keyboard shortcuts for power users. Accessibility features (ARIA labels, keyboard navigation).

[INSERT FIGURE 5.8: Component Interaction Diagram]""")
    ]
    
    for title, content in sections:
        self.doc.add_paragraph(title, style='CustomHeading1')
        self.doc.add_paragraph(content, style='CustomBody')
        self.doc.add_paragraph()
