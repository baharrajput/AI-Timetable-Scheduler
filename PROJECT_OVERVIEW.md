 
# AI Timetable Scheduler — Complete Project Overview

## Project ka Mukhtasar (Summary)

Yeh ek **AI-based University Timetable Scheduling System** hai jo **CSP (Constraint Satisfaction Problem)** algorithm use karta hai. Is system mein multiple universities ka data manage kiya ja sakta hai, timetable generate ki ja sakti hai, aur poori web interface se sab kuch control hota hai.

---

## Technologies Used (Istemal Hone Wali Cheezein)

| Category | Technology | Version |
|---|---|---|
| **Backend Language** | Python | 3.8+ |
| **Web Framework** | Flask | 3.1.3 |
| **Cross-Origin** | Flask-CORS | 6.0.2 |
| **Template Engine** | Jinja2 | 3.1.6 |
| **Frontend CSS** | Bootstrap | 5.3.0 |
| **Frontend Icons** | Font Awesome | 6.4.0 |
| **Frontend JS** | Vanilla JavaScript | ES6+ |
| **Data Storage** | JSON File (universities.json) | — |
| **AI Algorithm** | CSP Backtracking | Custom |

**Note:** Koi database (MySQL/PostgreSQL) use nahi hua. Sab data ek JSON file mein save hota hai.

---

## Project Folder Structure

```
AI_Timetable_Scheduler/
│
├── app.py                   ← Main Flask web server (BACKEND)
├── university_manager.py    ← University data CRUD operations (BACKEND)
├── scheduler_v2.py          ← CSP scheduling algorithm (AI ENGINE)
├── constraint_engine.py     ← Constraint checking logic (AI ENGINE)
├── main.py                  ← Console interface (optional, CLI)
├── scheduler.py             ← Old scheduler (basic, console only)
├── data.py                  ← Static demo data (console use)
│
├── universities.json        ← Database (JSON file, all data saved here)
│
├── templates/               ← HTML Pages (FRONTEND)
│   ├── base.html            ← Base layout (navbar, footer, CSS/JS imports)
│   ├── index.html           ← Dashboard (homepage)
│   ├── universities.html    ← All universities list
│   ├── university_detail.html ← Single university manage page
│   ├── create_university.html ← New university create karo
│   ├── schedule.html        ← Timetable generate karo
│   ├── view_schedule.html   ← Generated timetable view karo (with filters)
│   ├── timetable.html       ← Section-wise timetable
│   ├── free_slots.html      ← Free teachers/rooms/sections dekho
│   ├── statistics.html      ← Stats page
│   └── error.html           ← Error page (404 etc.)
│
├── requirements.txt         ← Python dependencies list
├── requirements_web.txt     ← Web-specific dependencies
└── .venv/                   ← Virtual environment (Python packages)
```

---

## Backend Files (Python) — Detailed

### 1. `app.py` — Flask Web Server
**Kaam:** Poore project ka main entry point. Browser se aane wali har request yahan handle hoti hai.

**Kya karta hai:**
- Flask app initialize karta hai
- Har web page ke liye route define karta hai (jaise `/universities`, `/university/<id>`)
- API endpoints provide karta hai JSON data ke liye (jaise `/api/add-teacher`)
- CSV import/export handle karta hai
- Timetable generate karne ka command scheduler ko deta hai
- Session management (current selected university yaad rakhta hai)

**Important Routes:**
```
GET  /                          → Dashboard
GET  /universities              → All universities list
GET  /university/<id>           → University detail page
GET  /create-university         → New university form
POST /create-university         → University banao
GET  /schedule                  → Schedule generate page
POST /api/generate-schedule     → CSP algorithm chalao
GET  /view-schedule/<id>        → Timetable dekho (filters ke sath)
GET  /free-slots/<id>           → Free slots matrix
GET  /api/download-timetable/<id> → CSV download
POST /api/add-department        → Department add karo
POST /api/add-teacher           → Teacher add karo
POST /api/add-room              → Room add karo
POST /api/add-section           → Section add karo
POST /api/add-subject           → Subject add karo
POST /api/update-department     → Department edit karo
POST /api/delete-department     → Department delete karo
POST /api/import-university-csv → CSV se poori university banao
```

---

### 2. `university_manager.py` — Data Manager
**Kaam:** JSON file se data read/write karna. Yeh ek "database layer" ki tarah kaam karta hai.

**Kya store karta hai:**
- Universities (name, city, established year)
- Departments (code, name, building)
- Teachers (name, specialization, max hours)
- Rooms (code, name, capacity, type: Lecture/Lab)
- Sections (code, student count)
- Subjects (code, name, type, credits, assigned teacher)
- Generated timetable data
- Scheduling statistics

**Important Methods:**
```python
create_university(name, city)
add_department(uni_id, dept_code, dept_name, building)
add_teacher(uni_id, dept_id, name, specialization, max_hours)
add_room(uni_id, dept_id, room_code, name, capacity, type)
add_section(uni_id, dept_id, section_code, student_count)
add_subject(uni_id, dept_id, code, name, type, credits, teacher_id)
update_department / delete_department
update_teacher / delete_teacher
update_room / delete_room
update_section / delete_section
update_subject / delete_subject
save_timetable(uni_id, timetable, stats)
get_timetable(uni_id)
```

**Data Migration:** `_normalize_sections()` method purane format (string) ko naye format (dict) mein convert karta hai on startup.

---

### 3. `scheduler_v2.py` — AI Scheduling Engine
**Kaam:** Yeh project ka asli AI engine hai. CSP backtracking algorithm use karke timetable generate karta hai.

**Algorithm kaise kaam karta hai:**
1. Har (section + subject) ke liye ek task banao
2. Har task ke liye sab possible (day, time_slot, room) combinations nikalo
3. Combinations ko shuffle karo (randomness ke liye)
4. Har combination try karo — constraints check karo
5. Agar constraints pass ho to schedule kar do, agle task par jao
6. Agar koi combination valid nahi to task "failed" mark karo

**Data Structures Used:**
- `timetables[uni_id][section_code][day][slot_id]` → class info ya None
- `teacher_schedules[uni_id][teacher_id][day][slot_id]` → busy ya free
- `room_schedules[uni_id][room_id][day][slot_id]` → busy ya free
- `section_schedules[uni_id][section_code][day][slot_id]` → busy ya free

---

### 4. `constraint_engine.py` — CSP Constraints
**Kaam:** Yeh define karta hai ke koi class schedule valid hai ya nahi. 6 constraints implement hain.

**6 Constraints:**

| # | Constraint Naam | Kya check karta hai |
|---|---|---|
| 1 | **Department Isolation** | Teacher sirf apne department ki rooms use kare |
| 2 | **Room Capacity** | Room mein itne students fit ho sakein |
| 3 | **Room Type Match** | Lab subject → Lab room, Lecture → Lecture room |
| 4 | **Teacher Availability** | Ek teacher ek waqt mein ek hi class de sakta hai |
| 5 | **Room Conflict** | Ek room ek waqt mein ek hi class ke liye |
| 6 | **Section Conflict** | Ek section ek waqt mein sirf ek subject parhay |

**Predicate Logic (IF-THEN rules):**
```
IF teacher already scheduled at (Monday, 9:00) 
THEN → FAIL (Teacher Availability violated)

IF room capacity is 30 but section has 60 students
THEN → FAIL (Room Capacity violated)
```

---

### 5. `main.py` — Console Interface
**Kaam:** Web browser ke baghair terminal mein timetable generate karna (optional, mostly testing ke liye).

**Options:**
1. Random Timetable Generate
2. CSP Backtracking Timetable
3. Compare Algorithms
4. View by Section / Teacher / Room
5. Statistics

---

### 6. `data.py` — Static Demo Data
**Kaam:** Console interface ke liye hardcoded sample data (departments, teachers, rooms). Web app is file ko use nahi karta — woh `universities.json` se kaam karta hai.

---

### 7. `scheduler.py` — Old Scheduler
**Kaam:** Purana basic scheduler jo sirf console ke liye tha. Web app `scheduler_v2.py` use karta hai.

---

## Frontend Files (HTML/CSS/JS) — Detailed

Sab HTML files `templates/` folder mein hain aur Jinja2 templating engine se render hoti hain.

### `base.html` — Master Layout
Yeh sab pages ka "baap" hai. Har dusri HTML file is mein `{% extends "base.html" %}` likhti hai.

**Kya include hai:**
- Bootstrap 5.3.0 CSS/JS (CDN se)
- Font Awesome 6.4.0 Icons (CDN se)
- Navigation bar (Dashboard, Universities, New University, Generate Schedule links)
- Loading spinner (jab API call hoti hai)
- Toast notification system (success/error messages)
- `apiCall()` JavaScript function (sab AJAX requests isi se hoti hain)
- Footer

---

### `index.html` — Dashboard
**URL:** `http://localhost:5000/`

**Kya dikhata hai:**
- Total universities, departments, teachers, rooms ka count (stat cards)
- Sab universities ki table (name, city, sections, teachers, rooms)
- "Open" button har university ke liye
- "Create New University" button

---

### `universities.html` — Universities List
**URL:** `http://localhost:5000/universities`

Sab universities cards format mein, har card mein quick stats aur buttons (Open, Generate, Delete).

---

### `university_detail.html` — University Management
**URL:** `http://localhost:5000/university/<uni_id>`

**Yeh sabse bara aur important frontend page hai.**

**6 Tabs:**
1. **Overview** — Summary stats
2. **Departments** — Add/Edit/Delete departments
3. **Teachers** — Add/Edit/Delete teachers
4. **Rooms** — Add/Edit/Delete rooms (Lecture + Lab)
5. **Sections** — Add/Edit/Delete sections
6. **Subjects** — Add/Edit/Delete subjects + CSV bulk import

**Edit/Delete Feature:**
- Har row mein blue pencil button (Edit) aur red trash button (Delete)
- Edit button → Bootstrap Modal khulta hai with pre-filled form
- Delete → Confirmation alert phir permanent delete

**5 Edit Modals:**
- `editDeptModal` — Department edit
- `editTeacherModal` — Teacher edit
- `editRoomModal` — Room edit
- `editSectionModal` — Section edit
- `editSubjectModal` — Subject edit (teacher dropdown automatically populate hota hai)

**CSV Import Tab:**
- Template download karo
- CSV upload karo → bulk data add hoga

---

### `create_university.html` — New University
**URL:** `http://localhost:5000/create-university`

**2 Modes:**
1. **Manual Entry** — Name aur city type karo
2. **Import from CSV** — Ek CSV file se poori university create ho jati hai (departments, teachers, rooms, sections, subjects sab)

**CSV Format:**
```
type,field1,field2,...
university,FAST University,Islamabad
department,CS,Computer Science,Block A
teacher,CS,Dr. Ahmed,AI,20
room,CS,CS101,CS Lecture Hall,60,Lecture
section,CS,CS-1A,35
subject,CS,CS101,Intro to CS,Lecture,3,Dr. Ahmed
```

---

### `schedule.html` — Generate Timetable
**URL:** `http://localhost:5000/schedule`

**Kya hai:**
- University select karo
- "Generate Schedule" button dabao
- CSP algorithm chalega
- Progress/result show hoga (scheduled, failed, completion rate, time)

---

### `view_schedule.html` — View Generated Timetable
**URL:** `http://localhost:5000/view-schedule/<uni_id>`

**Features:**
- Stats pills: Total Tasks, Scheduled, Failed, Rate, Time
- **4 Filters:** Department, Section, Teacher, Day
- Table: Day, Time, Section, Subject, Type, Teacher, Room, Dept
- "Download CSV" button (full timetable download)
- "Free Slots" button

**Filtering:** Client-side JavaScript se hota hai (page reload nahi hota).

---

### `timetable.html` — Section Timetable
**URL:** `http://localhost:5000/timetable/<uni_id>/<section_code>`

Ek section ki weekly timetable grid format mein (days × time slots).
- "Download CSV" button (sirf is section ki CSV)

---

### `free_slots.html` — Free Slots Viewer
**URL:** `http://localhost:5000/free-slots/<uni_id>`

**Color-coded Matrix:**
- Rows = Time Slots (9:00-10:30, 10:30-12:00, etc.)
- Columns = Days (Monday to Friday)
- **Green** = Sab free, **Blue** = Mostly free, **Yellow** = Mostly busy, **Red** = Sab busy

**Click any cell → Detail panel:**
- Free Teachers list
- Free Sections list
- Free Rooms list (with capacity and type)

**View Toggle:** Teachers / Sections / Rooms

---

### `statistics.html` — Statistics Page
Overall scheduling statistics, constraint violations summary.

---

## Data Flow (Kaise Kaam Karta Hai)

```
Browser (User clicks button)
    ↓
JavaScript (fetch/apiCall)
    ↓
Flask Route in app.py
    ↓
university_manager.py (data read/write)
    ↓
universities.json (actual file on disk)
    ↑
scheduler_v2.py (algorithm, calls manager)
    ↑
constraint_engine.py (validation predicates)
```

---

## Timetable Generation Flow

```
User clicks "Generate" on schedule.html
    ↓
POST /api/generate-schedule → app.py
    ↓
scheduler_v2.py: generate_timetable(uni_id)
    ↓
For each department → for each (section + subject):
    Create all valid (day, slot, room) options
    Shuffle randomly
    Try each option → check 6 constraints via constraint_engine.py
    First valid → schedule it
    None valid → mark as failed
    ↓
Save timetable to universities.json via manager.save_timetable()
    ↓
Return stats (scheduled, failed, rate, time_taken)
    ↓
Frontend shows result, redirects to view-schedule page
```

---

## CSV Download Feature

**Full Timetable:**
`GET /api/download-timetable/<uni_id>` → sab sections ki CSV ek file mein

**Per Section:**
`GET /api/download-section/<uni_id>/<section_code>` → sirf ek section ki CSV

**CSV Format:**
```
Section,Day,Time Slot,Subject,Type,Teacher,Room,Department
CS-1A,Monday,09:00 - 10:30,Data Structures,Lecture,Dr. Ahmed,CS101,CS
```

---

## API Endpoints Summary

| Method | Endpoint | Kaam |
|---|---|---|
| GET | `/api/free-slots/<uni_id>` | Free slots data (JSON) |
| GET | `/api/schedule-data/<uni_id>` | Full schedule data (JSON) |
| GET | `/api/download-timetable/<uni_id>` | CSV download |
| GET | `/api/csv-template/<entity>` | CSV template download |
| POST | `/api/generate-schedule` | Timetable generate karo |
| POST | `/api/add-department` | Department add |
| POST | `/api/add-teacher` | Teacher add |
| POST | `/api/add-room` | Room add |
| POST | `/api/add-section` | Section add |
| POST | `/api/add-subject` | Subject add |
| POST | `/api/update-department` | Department edit |
| POST | `/api/delete-department` | Department delete |
| POST | `/api/update-teacher` | Teacher edit |
| POST | `/api/delete-teacher` | Teacher delete |
| POST | `/api/update-room` | Room edit |
| POST | `/api/delete-room` | Room delete |
| POST | `/api/update-section` | Section edit |
| POST | `/api/delete-section` | Section delete |
| POST | `/api/update-subject` | Subject edit |
| POST | `/api/delete-subject` | Subject delete |
| POST | `/api/import-csv/<uni_id>` | Bulk CSV import |
| POST | `/api/import-university-csv` | Full university CSV import |
| POST | `/api/delete-university` | University delete |

---

## How to Run

```bash
# Step 1: Activate virtual environment
.venv\Scripts\activate       # Windows
source .venv/bin/activate    # Linux/Mac

# Step 2: Install dependencies (first time only)
pip install flask flask-cors

# Step 3: Run web app
python app.py

# Step 4: Open browser
http://localhost:5000

# Alternative: Console only (no browser)
python main.py
```

---

## Project mein kya AI hai?

1. **CSP Algorithm** — Constraint Satisfaction Problem ek classic AI technique hai. Jab timetable generate hoti hai to algorithm constraints check karta hai aur valid assignments dhundta hai — yeh AI search & planning ka hissa hai.

2. **Backtracking Search** — Agar koi slot valid nahi to algorithm dusra option try karta hai (backtrack). Yeh AI mein "informed search" ka hissa hai.

3. **Predicate Logic** — `constraint_engine.py` mein IF-THEN rules implement hain jo knowledge representation ka ek AI concept hai.

4. **Heuristics** — Combinations shuffle karke random diversity add ki jati hai taake algorithm ek hi pattern mein stuck na ho.

---

## Constraints (Pabandiyan) in Detail

### Hard Constraints (Lazmi)
1. **Teacher Conflict** → Ek teacher ek time par 2 jagah nahi
2. **Room Conflict** → Ek room ek time par 2 classes nahi
3. **Section Conflict** → Ek section ek time par 2 subjects nahi
4. **Room Type** → Lab subject ko Lab chahiye, Lecture ko Lecture Hall

### Soft Constraints (Behtar)
5. **Room Capacity** → Room mein students fit hone chahiye
6. **Department Isolation** → Teacher apne department ki rooms use kare

---

*Generated: 2026-06-06 | AI Timetable Scheduler Project Documentation*
