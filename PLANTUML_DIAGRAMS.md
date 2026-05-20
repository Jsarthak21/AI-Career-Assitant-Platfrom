# PlantUML Diagrams for Project Report

## Instructions:
1. Copy each diagram code block
2. Paste into PlantUML editor (https://www.plantuml.com/plantuml/uml/)
3. Export as PNG or SVG
4. Insert into report at specified locations

---

## Figure 1.1: Project Overview Flowchart

```plantuml
@startuml
skinparam backgroundColor #FEFEFE
skinparam handwritten false
skinparam defaultFontName Arial

title AI Career Assistant - Project Overview

rectangle "User" as user #LightBlue
rectangle "AI Career Assistant Platform" as platform #LightGreen {
  rectangle "Core Features" as core #Yellow {
    rectangle "Resume Analyzer" as resume
    rectangle "Interview Coach" as interview
    rectangle "Profile Management" as profile
  }
  
  rectangle "Advanced Features" as advanced #Orange {
    rectangle "Career Path Predictor" as career
    rectangle "Industry Trends" as trends
    rectangle "Rejection Insights" as rejection
    rectangle "Culture Fit" as culture
    rectangle "4 More Features" as more
  }
  
  rectangle "AI Engine" as ai #Pink {
    rectangle "Google Gemini 2.5" as gemini
    rectangle "NLP Processing" as nlp
    rectangle "Analysis Algorithms" as algo
  }
}

rectangle "Database" as db #LightGray

user --> platform
platform --> ai
platform --> db
ai --> gemini

@enduml
```

**Location:** Insert after section 1.1 (Page 11)

---

## Figure 1.2: System Features Diagram

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title System Features Overview

package "AI Career Assistant" {
  [Resume Analyzer] as RA
  [Interview Coach] as IC
  [Profile Management] as PM
  
  package "Advanced Tools" {
    [Career Path Predictor] as CPP
    [Industry Trends] as IT
    [Rejection Insights] as RI
    [Culture Fit] as CF
    [Emotion Analysis] as EA
    [Salary Negotiator] as SN
    [Peer Matching] as PMT
    [Interview Buddy] as IB
  }
}

actor User
actor "TP Officer" as TPO
actor Admin

User --> RA
User --> IC
User --> PM
User --> CPP
User --> IT
User --> RI
User --> CF
User --> EA
User --> SN
User --> PMT
User --> IB

TPO --> PM
TPO --> RA
TPO --> IC

Admin --> RA
Admin --> IC
Admin --> PM

@enduml
```

**Location:** Insert after section 1.2 (Page 13)

---

## Figure 3.1: Use Case Diagram

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor Student as S
actor "TP Officer" as TPO
actor Administrator as A

rectangle "AI Career Assistant System" {
  usecase "Register/Login" as UC1
  usecase "Upload Resume" as UC2
  usecase "Analyze Resume" as UC3
  usecase "Practice Interview" as UC4
  usecase "Get Feedback" as UC5
  usecase "Track Progress" as UC6
  usecase "Predict Career Path" as UC7
  usecase "View Industry Trends" as UC8
  usecase "Analyze Rejections" as UC9
  usecase "Check Culture Fit" as UC10
  usecase "Monitor Students" as UC11
  usecase "Generate Reports" as UC12
  usecase "Manage Users" as UC13
  usecase "Configure System" as UC14
}

S --> UC1
S --> UC2
S --> UC3
S --> UC4
S --> UC5
S --> UC6
S --> UC7
S --> UC8
S --> UC9
S --> UC10

TPO --> UC1
TPO --> UC11
TPO --> UC12

A --> UC1
A --> UC13
A --> UC14

UC3 ..> UC2 : <<include>>
UC5 ..> UC4 : <<include>>

@enduml
```

**Location:** Insert in section 3.1 (Page 31)

---

## Figure 4.1: System Architecture Diagram

```plantuml
@startuml
!define RECTANGLE class

skinparam backgroundColor #FEFEFE
title Three-Tier System Architecture

package "Presentation Layer" #LightBlue {
  [HTML5] as html
  [CSS3/Bootstrap 5] as css
  [JavaScript] as js
  [AJAX] as ajax
}

package "Application Layer" #LightGreen {
  [Flask Framework] as flask
  [Authentication Module] as auth
  [Resume Analyzer] as resume
  [Interview Coach] as interview
  [Advanced Features] as advanced
  [API Endpoints] as api
}

package "Data Layer" #LightYellow {
  database "SQLite Database" as db {
    [Users Table]
    [Resume Analysis]
    [Interview Sessions]
    [User Profiles]
  }
}

package "AI Layer" #Pink {
  [Google Gemini API] as gemini
  [NLP Processor] as nlp
  [Text Analyzer] as analyzer
}

html --> flask
css --> flask
js --> flask
ajax --> api

flask --> auth
flask --> resume
flask --> interview
flask --> advanced
flask --> api

auth --> db
resume --> db
interview --> db
advanced --> db

resume --> gemini
interview --> gemini
advanced --> gemini

gemini --> nlp
gemini --> analyzer

@enduml
```

**Location:** Insert in section 4.1 (Page 45)

---

## Figure 4.2: Three-Tier Architecture Detail

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Detailed Three-Tier Architecture

rectangle "Client Browser" as client #LightBlue

rectangle "Web Server" as web #LightGreen {
  rectangle "Flask Application" as flask
  rectangle "Session Manager" as session
  rectangle "Request Handler" as handler
}

rectangle "Business Logic" as logic #Yellow {
  rectangle "Authentication" as auth
  rectangle "File Processor" as file
  rectangle "Text Extractor" as extract
  rectangle "AI Integrator" as ai
  rectangle "Report Generator" as report
}

rectangle "Data Access" as data #Orange {
  rectangle "ORM Layer" as orm
  rectangle "Query Builder" as query
  rectangle "Connection Pool" as pool
}

database "Database" as db #LightGray {
  folder "Tables" {
    [users]
    [profiles]
    [analyses]
    [sessions]
  }
}

cloud "External Services" as external #Pink {
  [Google Gemini API]
  [AI Models]
}

client --> flask : HTTP/HTTPS
flask --> session
flask --> handler
handler --> auth
handler --> file
file --> extract
extract --> ai
ai --> external
ai --> report
auth --> orm
file --> orm
report --> orm
orm --> query
query --> pool
pool --> db

@enduml
```

**Location:** Insert in section 4.1 (Page 47)

---

## Figure 4.3: Database Schema (ER Diagram)

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Database Schema - Entity Relationship Diagram

entity "users" as users {
  * id : INTEGER <<PK>>
  --
  * email : TEXT <<UNIQUE>>
  * password_hash : TEXT
  name : TEXT
  phone : TEXT
  role : TEXT
  department : TEXT
  created_at : TIMESTAMP
}

entity "user_profiles" as profiles {
  * id : INTEGER <<PK>>
  --
  * user_id : INTEGER <<FK>>
  name : TEXT
  title : TEXT
  location : TEXT
  bio : TEXT
  skills : TEXT (JSON)
  interests : TEXT (JSON)
  resume_score : INTEGER
  interview_score : INTEGER
}

entity "user_activities" as activities {
  * id : INTEGER <<PK>>
  --
  * user_id : INTEGER <<FK>>
  * activity_type : TEXT
  * title : TEXT
  description : TEXT
  icon : TEXT
  color : TEXT
  created_at : TIMESTAMP
}

entity "job_recommendations" as jobs {
  * id : INTEGER <<PK>>
  --
  * user_id : INTEGER <<FK>>
  * role : TEXT
  * match_percentage : INTEGER
  category : TEXT
  created_at : TIMESTAMP
}

users ||--o{ profiles : "has"
users ||--o{ activities : "performs"
users ||--o{ jobs : "receives"

@enduml
```

**Location:** Insert in section 4.2 (Page 50)

---

## Figure 5.1: Authentication Flow Diagram

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title User Authentication Flow

actor User
participant "Login Page" as LP
participant "Flask Backend" as FB
participant "Auth Module" as AM
database "Database" as DB
participant "Session Manager" as SM

User -> LP : Enter credentials
LP -> FB : POST /login
FB -> AM : Validate input
AM -> AM : Sanitize data
AM -> DB : Query user by email
DB --> AM : User record
AM -> AM : Verify password hash
alt Authentication Success
  AM -> SM : Create session
  SM -> SM : Generate session token
  SM --> AM : Session created
  AM --> FB : Success + user data
  FB --> LP : Redirect to dashboard
  LP --> User : Show dashboard
else Authentication Failed
  AM --> FB : Error message
  FB --> LP : Show error
  LP --> User : Display error
end

@enduml
```

**Location:** Insert in section 5.2 (Page 74)

---

## Figure 5.2: Resume Analysis Workflow

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Resume Analysis Workflow

|User|
start
:Upload Resume File;

|Frontend|
:Validate File;
if (Valid?) then (yes)
  :Send to Backend;
else (no)
  :Show Error;
  stop
endif

|Backend|
:Receive File;
:Save Temporarily;
:Extract Text;

|Text Processor|
fork
  :Detect Sections;
fork again
  :Calculate Readability;
fork again
  :Extract Skills;
fork again
  :Check ATS Compatibility;
fork again
  :Analyze Content Quality;
end fork

|AI Module|
:Send to Gemini API;
:Generate Recommendations;

|Backend|
:Compile Results;
:Store in Database;
:Generate Response;

|Frontend|
:Display Results;
:Show Visualizations;
:Offer PDF Download;

|User|
:Review Analysis;
stop

@enduml
```

**Location:** Insert in section 5.3 (Page 78)

---

## Figure 5.3: Text Extraction Pipeline

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Text Extraction Pipeline

start

:Receive File;

if (File Type?) then (PDF)
  :Use PyPDF2;
  :Extract from pages;
elseif (DOCX)
  :Use python-docx;
  :Extract paragraphs;
elseif (TXT)
  :Direct read;
else (Unsupported)
  :Return error;
  stop
endif

:Clean Text;
:Remove special characters;
:Normalize whitespace;
:Fix encoding issues;

:Preprocess;
:Tokenize;
:Remove stopwords (optional);
:Lemmatize (optional);

:Return processed text;

stop

@enduml
```

**Location:** Insert in section 5.3 (Page 80)

---

## Figure 5.4: Interview Coach Process Flow

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Interview Coach Process Flow

actor User
participant "Frontend" as FE
participant "Backend API" as BE
participant "AI Module" as AI
database "Database" as DB

User -> FE : Select role & difficulty
FE -> BE : POST /api/interview-questions
BE -> AI : Generate questions
AI -> AI : Construct prompt
AI -> AI : Call Gemini API
AI --> BE : 5 questions
BE -> DB : Store questions
BE --> FE : Return questions
FE --> User : Display questions

loop For each question
  User -> FE : Type answer
  FE -> FE : Save locally
end

User -> FE : Submit all answers
FE -> BE : POST /api/interview-analyze-all
BE -> AI : Analyze answers
AI -> AI : Evaluate each answer
AI -> AI : Calculate scores
AI -> AI : Generate feedback
AI --> BE : Analysis results
BE -> DB : Store results
BE --> FE : Return analysis
FE --> User : Display feedback

@enduml
```

**Location:** Insert in section 5.4 (Page 84)

---

## Figure 5.5: Question Generation Flow

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title AI Question Generation Flow

start

:Receive request\n(role, difficulty);

:Build AI prompt;
note right
  Include:
  - Role category
  - Difficulty level
  - Question types
  - Format requirements
end note

:Send to Gemini API;

:Receive response;

:Parse JSON;

if (Valid JSON?) then (yes)
  :Extract questions;
else (no)
  :Clean response;
  :Retry parsing;
  if (Success?) then (yes)
    :Extract questions;
  else (no)
    :Use fallback questions;
  endif
endif

:Validate questions;
note right
  Check:
  - 5 questions present
  - All fields complete
  - Appropriate difficulty
end note

:Store in database;

:Return to frontend;

stop

@enduml
```

**Location:** Insert in section 5.4 (Page 86)

---

## Figure 6.1: Testing Pyramid

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Testing Pyramid

rectangle "Manual Testing" as manual #LightBlue {
  [Exploratory Testing]
  [User Acceptance Testing]
}

rectangle "UI Tests" as ui #LightGreen {
  [End-to-End Tests]
  [Integration Tests]
}

rectangle "API Tests" as api #Yellow {
  [API Integration Tests]
  [Component Tests]
}

rectangle "Unit Tests" as unit #Orange {
  [Function Tests]
  [Module Tests]
  [Class Tests]
}

manual -[hidden]down-> ui
ui -[hidden]down-> api
api -[hidden]down-> unit

note right of manual
  Least number
  Most expensive
  Slowest
end note

note right of unit
  Most number
  Least expensive
  Fastest
end note

@enduml
```

**Location:** Insert in section 6.1 (Page 97)

---

## Figure 7.1: System Performance Metrics

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title System Performance Metrics

rectangle "Performance Metrics" {
  card "Resume Analysis" as RA {
    usecase "8-12 seconds" as RA_time
    usecase "95% accuracy" as RA_acc
  }
  
  card "Interview Questions" as IQ {
    usecase "5-8 seconds" as IQ_time
    usecase "91% quality" as IQ_qual
  }
  
  card "Answer Analysis" as AA {
    usecase "15-20 seconds" as AA_time
    usecase "89% accuracy" as AA_acc
  }
  
  card "Concurrent Users" as CU {
    usecase "20+ users" as CU_num
    usecase "No degradation" as CU_perf
  }
  
  card "User Satisfaction" as US {
    usecase "SUS Score: 82" as US_score
    usecase "94% confident" as US_conf
  }
}

@enduml
```

**Location:** Insert in section 7.5 (Page 129)

---

## Additional Diagrams

### Component Interaction Diagram

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Component Interaction Diagram

component "User Interface" as UI
component "API Gateway" as API
component "Authentication" as Auth
component "Resume Analyzer" as RA
component "Interview Coach" as IC
component "AI Integration" as AI
component "Database Manager" as DB
component "File Processor" as FP
component "Report Generator" as RG

UI --> API : HTTP Requests
API --> Auth : Validate Session
Auth --> DB : Check Credentials
API --> RA : Analyze Resume
API --> IC : Coach Interview
RA --> FP : Process File
RA --> AI : Get Insights
IC --> AI : Generate Questions
IC --> AI : Analyze Answers
RA --> RG : Create Report
RA --> DB : Store Results
IC --> DB : Store Results

@enduml
```

**Location:** Insert in section 5.7 (Page 94)

---

### Deployment Diagram

```plantuml
@startuml
skinparam backgroundColor #FEFEFE

title Deployment Architecture

node "Client Device" {
  [Web Browser]
}

node "Web Server" {
  [Flask Application]
  [Static Files]
}

node "Application Server" {
  [Business Logic]
  [AI Modules]
  [File Processor]
}

database "Database Server" {
  [SQLite/PostgreSQL]
}

cloud "External Services" {
  [Google Gemini API]
}

[Web Browser] --> [Flask Application] : HTTPS
[Flask Application] --> [Business Logic] : Internal
[Business Logic] --> [SQLite/PostgreSQL] : SQL
[Business Logic] --> [Google Gemini API] : REST API

@enduml
```

**Location:** Can be used in Chapter 4 or 5

---

## Notes for Report:

1. **Figure Placement:** Insert figures immediately after they are first referenced in the text
2. **Figure Captions:** Add descriptive captions below each figure
3. **Figure Numbers:** Maintain sequential numbering (1.1, 1.2, 4.1, 4.2, etc.)
4. **Resolution:** Export diagrams at 300 DPI for print quality
5. **Format:** PNG with transparent background or SVG for scalability
6. **Size:** Ensure diagrams fit within page margins (6-7 inches wide)
7. **Colors:** Use consistent color scheme matching the application theme

## How to Generate:

1. Visit: https://www.plantuml.com/plantuml/uml/
2. Copy diagram code
3. Paste in editor
4. Click "Submit"
5. Download PNG or SVG
6. Insert in Word document at specified location

