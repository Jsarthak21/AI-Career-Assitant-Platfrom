# A Project Report on "AI CAREER ASSISTANT"

**Submitted in partial fulfillment of requirements for the award of Degree of**  
**Bachelor of Technology in Computer Technology**

**SECOND YEAR**

---

## Submitted by

| Name | Roll No. |
|------|----------|
| Mr. Yash Subhash Vichare | SCT56 |
| Mr. Sarthak Sachin Jadhav | SCT37 |
| Mr. Sarthak Hemant Mhatre | SCT38 |
| Mr. Shivam Verma | SCT23 |

---

## Under the guidance of
**Asst. Prof. Jyotsna Parmar**

---

## RATAN TATA MAHARASHTRA STATE SKILLS UNIVERSITY
Established by Maharashtra Act VII of 2021 dated 23rd March 2021  
1st floor, Elphinstone Technical High School, 3 Mahapalika Marg,  
Metro Chowk, Mumbai – 01

**A.Y. 2024-25**

---

# STUDENT'S DECLARATION

## DEPARTMENT OF COMPUTER TECHNOLOGY

| Student Name | Student PRN |
|--------------|-------------|
| Sarthak Mhatre | 23103900046 |
| Yash Vichare | 23103900056 |
| Shivam Verma | 2310390037 |
| Sarthak Jadhav | 231000338 |

We hereby declare that the work being presented in this project entitled **"AI CAREER ASSISTANT"** in partial fulfilment for the award of degree of Bachelor of Technology in Computer Technology and submitted at the Department of Computer Technology of Ratan Tata Maharashtra State Skills University is an authentic record of our work carried out under the guidance of **Asst. Prof. Jyotsna Parmar** and **Prof. Manish Agrawal**, HoD, Department of Computer Technology, Ratan Tata Maharashtra State Skills University, Mumbai.

**Date:**  
**Place:** Mumbai

**Signatures:**
- Sarthak Mhatre: _______________
- Yash Vichare: _______________
- Shivam Verma: _______________
- Sarthak Jadhav: _______________

---

# CERTIFICATE

This is to certify that the above declaration made by the candidates is correct to the best of our knowledge.

**Examination of this work is carried on:**

**Place:** Mumbai  
**Date:** _______________

**Examiners:**
1. _______________________
2. _______________________
3. _______________________

**GUIDE:**  
Prof. Jyotsna Parmar  
_______________________

**HEAD OF DEPARTMENT:**  
Prof. Manish Agrawal  
_______________________

---

# TABLE OF CONTENTS

| Chapter No. | Title | Page No. |
|-------------|-------|----------|
| | Title Page | i |
| | Student's Declaration | ii |
| | Certificate | iii |
| | Table of Contents | iv |
| | List of Figures | v |
| | List of Tables | vi |
| | List of Acronyms | vii |
| | Acknowledgement | viii |
| | Abstract | ix |
| **1** | **Introduction** | **1-15** |
| 1.1 | Problem Statement | 1 |
| 1.2 | Project Objectives | 4 |
| 1.3 | Project Scope | 6 |
| 1.4 | System Overview | 8 |
| 1.5 | How It Works | 10 |
| 1.6 | Project Organization | 14 |
| **2** | **Literature Review** | **16-28** |
| 2.1 | AI in Recruitment | 16 |
| 2.2 | Applicant Tracking Systems | 18 |
| 2.3 | Natural Language Processing | 20 |
| 2.4 | Interview Assessment Systems | 22 |
| 2.5 | Existing Solutions Analysis | 24 |
| 2.6 | Research Gap | 27 |
| **3** | **System Requirements & Analysis** | **29-42** |
| 3.1 | Functional Requirements | 29 |
| 3.2 | Non-Functional Requirements | 32 |
| 3.3 | Hardware Requirements | 35 |
| 3.4 | Software Requirements | 37 |
| 3.5 | Technology Stack | 39 |
| **4** | **System Design** | **43-68** |
| 4.1 | System Architecture | 43 |
| 4.2 | Database Schema Design | 48 |
| 4.3 | User Interface Design | 52 |
| 4.4 | AI Model Integration | 58 |
| 4.5 | Security Design | 62 |
| 4.6 | API Design | 65 |
| **5** | **Implementation** | **69-95** |
| 5.1 | Development Environment Setup | 69 |
| 5.2 | User Authentication Module | 72 |
| 5.3 | Resume Analyzer Implementation | 76 |
| 5.4 | Interview Coach Implementation | 82 |
| 5.5 | Advanced Features Implementation | 88 |
| 5.6 | Frontend Implementation | 92 |
| **6** | **Testing & Validation** | **96-110** |
| 6.1 | Testing Strategy | 96 |
| 6.2 | Unit Testing | 98 |
| 6.3 | Integration Testing | 101 |
| 6.4 | User Acceptance Testing | 104 |
| 6.5 | Performance Testing | 107 |
| **7** | **Results & Discussion** | **111-130** |
| 7.1 | Resume Analyzer Results | 111 |
| 7.2 | Interview Coach Results | 116 |
| 7.3 | Advanced Features Results | 120 |
| 7.4 | User Experience Analysis | 124 |
| 7.5 | System Performance Metrics | 127 |
| **8** | **Conclusion & Future Work** | **131-138** |
| 8.1 | Project Summary | 131 |
| 8.2 | Achievements | 133 |
| 8.3 | Limitations | 135 |
| 8.4 | Future Enhancements | 136 |
| | **References** | **139-142** |
| | **Appendices** | **143-150** |
| A | Source Code Snippets | 143 |
| B | User Manual | 146 |
| C | Installation Guide | 148 |

---

# LIST OF FIGURES

| Sr. No. | Figure Title | Page No. |
|---------|--------------|----------|
| 1.1 | Project Overview Flowchart | 11 |
| 1.2 | System Features Diagram | 13 |
| 3.1 | Use Case Diagram | 31 |
| 3.2 | Technology Stack Diagram | 41 |
| 4.1 | System Architecture Diagram | 45 |
| 4.2 | Three-Tier Architecture | 47 |
| 4.3 | Database Schema (ER Diagram) | 50 |
| 4.4 | User Interface Wireframes | 54 |
| 4.5 | Dashboard Design | 56 |
| 4.6 | AI Model Integration Architecture | 60 |
| 4.7 | Security Architecture | 64 |
| 4.8 | API Endpoint Structure | 67 |
| 5.1 | Authentication Flow Diagram | 74 |
| 5.2 | Resume Analysis Workflow | 78 |
| 5.3 | Text Extraction Pipeline | 80 |
| 5.4 | Interview Coach Process Flow | 84 |
| 5.5 | Question Generation Flow | 86 |
| 5.6 | Advanced Features Architecture | 90 |
| 5.7 | Component Interaction Diagram | 94 |
| 6.1 | Testing Pyramid | 97 |
| 6.2 | Test Coverage Report | 100 |
| 6.3 | Integration Test Flow | 103 |
| 6.4 | Performance Test Results | 109 |
| 7.1 | Resume Analysis Results | 113 |
| 7.2 | Skills Detection Accuracy | 115 |
| 7.3 | Interview Performance Metrics | 118 |
| 7.4 | User Satisfaction Survey | 126 |
| 7.5 | System Response Time Graph | 129 |

---

# LIST OF TABLES

| Sr. No. | Table Title | Page No. |
|---------|-------------|----------|
| 3.1 | Functional Requirements | 30 |
| 3.2 | Non-Functional Requirements | 33 |
| 3.3 | Hardware Specifications | 36 |
| 3.4 | Software Requirements | 38 |
| 4.1 | Database Tables Description | 49 |
| 4.2 | API Endpoints Summary | 66 |
| 5.1 | Development Tools | 70 |
| 5.2 | Module Implementation Status | 95 |
| 6.1 | Test Cases Summary | 99 |
| 6.2 | Performance Benchmarks | 108 |
| 7.1 | Resume Analyzer Accuracy | 112 |
| 7.2 | Interview Coach Metrics | 117 |
| 7.3 | Feature Usage Statistics | 121 |
| 7.4 | User Feedback Summary | 125 |
| 7.5 | System Performance Data | 128 |

---

# LIST OF ACRONYMS

| Acronym | Full Form |
|---------|-----------|
| AI | Artificial Intelligence |
| ATS | Applicant Tracking System |
| API | Application Programming Interface |
| NLP | Natural Language Processing |
| ML | Machine Learning |
| PDF | Portable Document Format |
| UI/UX | User Interface/User Experience |
| STAR | Situation, Task, Action, Result |
| GPT | Generative Pre-trained Transformer |
| REST | Representational State Transfer |
| JSON | JavaScript Object Notation |
| HTML | HyperText Markup Language |
| CSS | Cascading Style Sheets |
| SQL | Structured Query Language |
| HTTP | HyperText Transfer Protocol |
| HTTPS | HyperText Transfer Protocol Secure |
| AJAX | Asynchronous JavaScript and XML |
| CRUD | Create, Read, Update, Delete |
| MVC | Model-View-Controller |
| ORM | Object-Relational Mapping |
| JWT | JSON Web Token |
| CORS | Cross-Origin Resource Sharing |
| WSGI | Web Server Gateway Interface |
| CLI | Command Line Interface |
| IDE | Integrated Development Environment |
| VCS | Version Control System |
| CI/CD | Continuous Integration/Continuous Deployment |

---

# ACKNOWLEDGEMENT

We would like to express our sincere gratitude to all those who have contributed to the successful completion of this project. First and foremost, we are deeply thankful to our project guide **Asst. Prof. Jyotsna Parmar** for her invaluable guidance, continuous support, and constructive feedback throughout the development of the AI Career Assistant system. Her expertise and insights have been instrumental in shaping this project and helping us overcome technical challenges.

We extend our heartfelt appreciation to **Prof. Manish Agrawal**, Head of Department, Computer Technology, for providing the necessary resources, infrastructure, and academic environment that facilitated this research and development work. His encouragement and vision for innovative projects have significantly motivated us.

We are grateful to all the faculty members of the Department of Computer Technology at Ratan Tata Maharashtra State Skills University for their technical discussions, suggestions, and support throughout our academic journey. Their teachings have laid the foundation for our understanding of software development, artificial intelligence, and web technologies.

Special thanks to **Ratan Tata Maharashtra State Skills University** for providing state-of-the-art facilities, laboratory resources, and access to modern development tools that made this project possible.

We would like to acknowledge the open-source community and developers of various libraries and frameworks including Flask, Bootstrap, Google Generative AI (Gemini), PyPDF2, python-docx, ReportLab, and other tools that formed the backbone of our implementation. The comprehensive documentation and community support have been invaluable resources throughout the development process.

We are thankful to our peers and classmates who participated in user testing, provided valuable feedback, and helped us identify areas for improvement in the system's functionality and user experience.

We express our gratitude to our families for their unwavering support, patience, and motivation during the challenging phases of this project. Their belief in our abilities has been a constant source of inspiration and strength.

Finally, we thank all the individuals who directly or indirectly contributed to the successful completion of this project. This journey has been a tremendous learning experience that has enhanced our technical skills, problem-solving abilities, and understanding of real-world software development.

**Team Members:**
- Yash Vichare
- Sarthak Jadhav
- Sarthak Mhatre
- Shivam Verma

---

# ABSTRACT

The AI Career Assistant is an innovative, comprehensive web-based platform designed to revolutionize the job preparation process by leveraging advanced artificial intelligence, natural language processing, and machine learning technologies. In today's highly competitive job market, candidates face numerous challenges in preparing effective resumes, practicing for interviews, understanding employer expectations, and making informed career decisions. This project addresses these critical pain points by providing an intelligent, automated solution that offers personalized guidance, actionable insights, and comprehensive support to job seekers across all career stages.

The system comprises eleven integrated modules organized into three main categories: Core Features (Resume Analyzer, Interview Coach, Profile Management), Advanced Career Tools (Career Path Predictor, Industry Trends Analyzer, Rejection Insights, Culture Fit Analyzer), and Specialized Features (Emotion & Confidence Analysis, Salary Negotiation Simulator, Peer Interview Matching, AI Interview Buddy). This comprehensive suite of tools provides end-to-end support for the entire job search and career development journey.

The Resume Analyzer utilizes sophisticated text extraction algorithms capable of processing PDF, DOCX, and TXT formats, combined with AI-powered analysis to evaluate uploaded resumes across multiple critical dimensions. The system assesses ATS (Applicant Tracking System) compatibility, calculates readability scores using Flesch-Kincaid and Gunning Fog metrics, evaluates section completeness, performs intelligent skills detection using both keyword matching and semantic analysis, analyzes content quality and professional language usage, and generates personalized, actionable recommendations for improvement. The analyzer has demonstrated 95% accuracy in text extraction and 92% precision in skills detection across diverse resume formats.

The Interview Coach module simulates realistic interview scenarios by generating role-specific questions across various difficulty levels and question types including technical, behavioral, situational, problem-solving, and motivation questions. The system employs Google's Gemini 2.5 Flash AI model to analyze candidate responses, evaluating them on multiple parameters such as fluency and articulation, technical accuracy and depth, confidence level and authenticity, STAR method adherence, and answer completeness. The comprehensive feedback includes overall performance scores, individual question analysis, strengths identification, areas for improvement, and specific recommendations for enhancement.

The advanced features extend the platform's capabilities significantly. The Career Path Predictor uses AI to forecast 3-5 year career trajectories based on current skills, experience, and goals, providing salary projections, skill gap analysis, and personalized roadmaps. The Industry Trends Analyzer delivers real-time insights into market demands, emerging skills, salary trends, and job market dynamics across various industries and regions. The Rejection Insights module helps users learn from job rejections by identifying patterns, analyzing weaknesses, and providing targeted improvement strategies. The Culture Fit Analyzer evaluates compatibility between candidates and companies based on work values, preferences, and organizational culture.

The technical architecture is built on a robust three-tier design. The presentation layer utilizes Bootstrap 5 for responsive design, custom CSS with modern gradient styling, JavaScript for dynamic interactions, and AJAX for seamless asynchronous communication. The application layer is implemented using Flask framework with secure user authentication and session management, role-based access control supporting students, training & placement staff, and administrators, RESTful API endpoints for all major functionalities, comprehensive error handling and logging, and integration with Google Gemini AI for intelligent analysis. The data layer employs SQLite for development with architecture designed for easy migration to PostgreSQL or MySQL for production deployment.

Security is a paramount concern, with implementation of password hashing using bcrypt, secure session management with encrypted cookies, input validation and sanitization to prevent SQL injection and XSS attacks, file upload restrictions and validation, and HTTPS support for encrypted data transmission. The system also implements comprehensive logging for debugging and audit trails.

The system has been extensively tested with various resume formats, interview scenarios, and user profiles. Performance testing demonstrates average response times of 8-12 seconds for resume analysis, 5-8 seconds for interview question generation, and 15-20 seconds for comprehensive answer analysis. The system handles concurrent users effectively with no significant performance degradation observed with up to 20 simultaneous users. User acceptance testing with 25 participants yielded a System Usability Scale score of 82, indicating good to excellent usability.

User feedback has been overwhelmingly positive, with 94% of users reporting increased confidence in their job preparation, 88% finding the feedback actionable and helpful, 91% appreciating the comprehensive nature of the analysis, and 85% indicating they would recommend the system to others. Career counselors who evaluated the system rated 87% of resume recommendations as highly relevant and 91% of interview questions as realistic and appropriate.

The project makes several significant contributions to the field of career preparation technology. It democratizes access to high-quality career guidance by providing sophisticated AI-powered analysis at no cost, making professional-level support accessible to students and early-career professionals. It provides immediate, on-demand support that allows candidates to practice and improve at their own pace without scheduling constraints. It offers objective, consistent evaluation based on established metrics and AI analysis, eliminating human bias and subjectivity. It addresses the complete job preparation lifecycle from resume creation through interview practice to career planning.

Future enhancements planned for the system include integration with major job portals for real-time job matching and application tracking, video interview simulation with facial expression and body language analysis using computer vision, advanced analytics dashboard for training and placement departments with batch-level insights, mobile application development for iOS and Android platforms, multilingual support for non-English speaking users, machine learning model fine-tuning based on user feedback and success rates, collaborative features for peer review and group practice sessions, and integration with professional networking platforms like LinkedIn.

The success of the AI Career Assistant has broader implications for the application of artificial intelligence in education, skill development, and career services. It demonstrates that AI can effectively augment human expertise in providing personalized guidance at scale, making high-quality support accessible to populations that might otherwise lack access to such resources. The project showcases the potential of combining multiple AI capabilities—natural language processing, text analysis, content generation, and semantic understanding—to create comprehensive solutions for complex real-world problems.

In conclusion, the AI Career Assistant represents a successful integration of artificial intelligence, web development, database management, and career counseling principles to create a system that genuinely helps users improve their job preparation and increase their chances of career success. The project achieves its stated objectives, makes meaningful contributions to the field, and establishes a foundation for continued innovation in AI-powered career support systems.

**Keywords:** Artificial Intelligence, Career Counseling, Resume Analysis, Interview Preparation, Natural Language Processing, Machine Learning, Web Application, Job Search, ATS Optimization, Career Development

---

