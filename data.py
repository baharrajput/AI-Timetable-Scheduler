# =====================================================================
# AI TIMETABLE SCHEDULER - DATA MODULE
# Contains all dataset and constants for the scheduling system
# =====================================================================

# Define departments and their classes/sections
DEPARTMENTS = {
    'BSCS': {
        'name': 'Bachelor of Science in Computer Science',
        'sections': ['CS-1A', 'CS-1B', 'CS-2A', 'CS-2B', 'CS-3A', 'CS-3B', 'CS-4A', 'CS-4B']
    },
    'BSAI': {
        'name': 'Bachelor of Science in Artificial Intelligence',
        'sections': ['AI-1A', 'AI-1B', 'AI-2A', 'AI-2B', 'AI-3A', 'AI-3B', 'AI-4A', 'AI-4B']
    },
    'BSSE': {
        'name': 'Bachelor of Science in Software Engineering',
        'sections': ['SE-1A', 'SE-1B', 'SE-2A', 'SE-2B', 'SE-3A', 'SE-3B', 'SE-4A', 'SE-4B']
    }
}

# Define subjects for each department - FURTHER OPTIMIZED: 5 subjects (4 lectures + 1 lab)
SUBJECTS = {
    'BSCS': [
        {'name': 'Introduction to Computer Science', 'code': 'CS101', 'type': 'Lecture', 'credit': 3},
        {'name': 'Data Structures', 'code': 'CS102', 'type': 'Lecture', 'credit': 3},
        {'name': 'Database Management', 'code': 'CS103', 'type': 'Lecture', 'credit': 3},
        {'name': 'Web Development', 'code': 'CS104', 'type': 'Lecture', 'credit': 3},
        {'name': 'Programming in Python', 'code': 'CS105', 'type': 'Lab', 'credit': 2},
    ],
    'BSAI': [
        {'name': 'Introduction to AI', 'code': 'AI101', 'type': 'Lecture', 'credit': 3},
        {'name': 'Machine Learning', 'code': 'AI102', 'type': 'Lecture', 'credit': 3},
        {'name': 'Deep Learning', 'code': 'AI103', 'type': 'Lecture', 'credit': 3},
        {'name': 'Natural Language Processing', 'code': 'AI104', 'type': 'Lecture', 'credit': 3},
        {'name': 'AI Programming Lab', 'code': 'AI105', 'type': 'Lab', 'credit': 2},
    ],
    'BSSE': [
        {'name': 'Software Engineering Principles', 'code': 'SE101', 'type': 'Lecture', 'credit': 3},
        {'name': 'Software Design Patterns', 'code': 'SE102', 'type': 'Lecture', 'credit': 3},
        {'name': 'Software Testing', 'code': 'SE103', 'type': 'Lecture', 'credit': 3},
        {'name': 'DevOps and Cloud', 'code': 'SE104', 'type': 'Lecture', 'credit': 3},
        {'name': 'SE Project Lab', 'code': 'SE105', 'type': 'Lab', 'credit': 2},
    ]
}

# Define teachers for each department
TEACHERS = {
    'BSCS': [
        {'id': 'T001', 'name': 'Dr. Ahmed Hassan', 'specialization': 'Data Structures', 'max_hours': 24},
        {'id': 'T002', 'name': 'Prof. Fatima Khan', 'specialization': 'Database Systems', 'max_hours': 24},
        {'id': 'T003', 'name': 'Dr. Muhammad Ali', 'specialization': 'Web Development', 'max_hours': 24},
        {'id': 'T004', 'name': 'Ms. Ayesha Malik', 'specialization': 'Programming', 'max_hours': 24},
        {'id': 'T005', 'name': 'Prof. Hassan Ahmed', 'specialization': 'CS Fundamentals', 'max_hours': 20},
    ],
    'BSAI': [
        {'id': 'T006', 'name': 'Dr. Imran Hussain', 'specialization': 'Machine Learning', 'max_hours': 24},
        {'id': 'T007', 'name': 'Prof. Zainab Nasir', 'specialization': 'Deep Learning', 'max_hours': 24},
        {'id': 'T008', 'name': 'Dr. Bilal Khan', 'specialization': 'NLP', 'max_hours': 24},
        {'id': 'T009', 'name': 'Ms. Hira Faisal', 'specialization': 'AI Fundamentals', 'max_hours': 24},
        {'id': 'T010', 'name': 'Prof. Mustafa Ali', 'specialization': 'Computer Vision', 'max_hours': 20},
    ],
    'BSSE': [
        {'id': 'T011', 'name': 'Dr. Qadir Hassan', 'specialization': 'Software Architecture', 'max_hours': 24},
        {'id': 'T012', 'name': 'Prof. Sana Ahmed', 'specialization': 'Design Patterns', 'max_hours': 24},
        {'id': 'T013', 'name': 'Dr. Usman Ali', 'specialization': 'Testing & QA', 'max_hours': 24},
        {'id': 'T014', 'name': 'Ms. Layla Khan', 'specialization': 'DevOps', 'max_hours': 24},
        {'id': 'T015', 'name': 'Prof. Viqar Ahmed', 'specialization': 'SE Principles', 'max_hours': 20},
    ]
}

# Define regular lecture rooms
LECTURE_ROOMS = [
    {'id': 'LR101', 'name': 'Lecture Hall 101', 'capacity': 60, 'building': 'Academic Block A'},
    {'id': 'LR102', 'name': 'Lecture Hall 102', 'capacity': 60, 'building': 'Academic Block A'},
    {'id': 'LR103', 'name': 'Lecture Hall 103', 'capacity': 40, 'building': 'Academic Block A'},
    {'id': 'LR104', 'name': 'Lecture Hall 104', 'capacity': 40, 'building': 'Academic Block B'},
    {'id': 'LR105', 'name': 'Lecture Hall 105', 'capacity': 50, 'building': 'Academic Block B'},
    {'id': 'LR106', 'name': 'Lecture Hall 106', 'capacity': 50, 'building': 'Academic Block B'},
    {'id': 'LR107', 'name': 'Lecture Hall 107', 'capacity': 35, 'building': 'Academic Block C'},
    {'id': 'LR108', 'name': 'Lecture Hall 108', 'capacity': 35, 'building': 'Academic Block C'},
    {'id': 'LR109', 'name': 'Lecture Hall 109', 'capacity': 45, 'building': 'Academic Block C'},
    {'id': 'LR110', 'name': 'Lecture Hall 110', 'capacity': 45, 'building': 'Academic Block D'},
    {'id': 'LR111', 'name': 'Lecture Hall 111', 'capacity': 55, 'building': 'Academic Block D'},
]

# Define laboratory rooms
LAB_ROOMS = [
    {'id': 'LAB01', 'name': 'Computer Lab 01', 'capacity': 30, 'building': 'CS Building', 'equipment': 'Computers'},
    {'id': 'LAB02', 'name': 'Computer Lab 02', 'capacity': 30, 'building': 'CS Building', 'equipment': 'Computers'},
    {'id': 'LAB03', 'name': 'Computer Lab 03', 'capacity': 25, 'building': 'AI Building', 'equipment': 'Computers with GPU'},
    {'id': 'LAB04', 'name': 'Computer Lab 04', 'capacity': 25, 'building': 'AI Building', 'equipment': 'Computers with GPU'},
    {'id': 'LAB05', 'name': 'SE Lab 01', 'capacity': 30, 'building': 'SE Building', 'equipment': 'Computers'},
    {'id': 'LAB06', 'name': 'SE Lab 02', 'capacity': 30, 'building': 'SE Building', 'equipment': 'Computers'},
    {'id': 'LAB07', 'name': 'Research Lab', 'capacity': 20, 'building': 'Research Wing', 'equipment': 'Advanced Setup'},
    {'id': 'LAB08', 'name': 'AI Research Lab', 'capacity': 15, 'building': 'AI Building', 'equipment': 'Advanced AI Setup'},
]

# Define time slots (in 24-hour format) - EXPANDED: 8AM-5PM (9 slots)
TIME_SLOTS = [
    {'id': 'TS0', 'time': '08:00-09:00', 'period': 'Early Morning', 'slot': 0},
    {'id': 'TS1', 'time': '09:00-10:00', 'period': 'Morning', 'slot': 1},
    {'id': 'TS2', 'time': '10:00-11:00', 'period': 'Morning', 'slot': 2},
    {'id': 'TS3', 'time': '11:00-12:00', 'period': 'Morning', 'slot': 3},
    {'id': 'TS4', 'time': '12:00-13:00', 'period': 'Noon', 'slot': 4},
    {'id': 'TS5', 'time': '13:00-14:00', 'period': 'Afternoon', 'slot': 5},
    {'id': 'TS6', 'time': '14:00-15:00', 'period': 'Afternoon', 'slot': 6},
    {'id': 'TS7', 'time': '15:00-16:00', 'period': 'Afternoon', 'slot': 7},
    {'id': 'TS8', 'time': '16:00-17:00', 'period': 'Late Afternoon', 'slot': 8},
]

# Define days of the week
DAYS_OF_WEEK = [
    {'id': 'D1', 'name': 'Monday', 'short': 'Mon'},
    {'id': 'D2', 'name': 'Tuesday', 'short': 'Tue'},
    {'id': 'D3', 'name': 'Wednesday', 'short': 'Wed'},
    {'id': 'D4', 'name': 'Thursday', 'short': 'Thu'},
    {'id': 'D5', 'name': 'Friday', 'short': 'Fri'},
]

# Define constraints
CONSTRAINTS = {
    # Teacher maximum hours per week - SIGNIFICANTLY EXPANDED
    'max_teacher_hours': 24,  # was 20, increased to allow more classes
    
    # Room capacity requirement (minimum % of section size)
    'min_room_capacity_ratio': 0.65,  # was 0.75, further relaxed for more flexibility
    
    # Preferred room types for subjects
    'preferred_rooms': {
        'Lab': 'LAB',  # Lab subjects prefer lab rooms
        'Lecture': 'LR'  # Lecture subjects prefer lecture rooms
    },
    
    # Maximum classes per day per section - EXPANDED
    'max_classes_per_day': 8,
    
    # Break between lectures (in slots) - can be reduced for better packing
    'min_break_between_classes': 0,  # Allow consecutive classes for flexibility
    
    # No classes after a certain time (optional) - EXTENDED
    'no_classes_after_slot': 9,  # Allow until last slot (TS8)
    
    # Lunch break consideration - ADJUSTED for new time format
    'lunch_break_slots': [4],  # TS4 is noon break (12:00-13:00)
}

# Define section sizes (approximate class sizes)
SECTION_SIZES = {
    'CS-1A': 35, 'CS-1B': 35, 'CS-2A': 32, 'CS-2B': 32,
    'CS-3A': 28, 'CS-3B': 28, 'CS-4A': 25, 'CS-4B': 25,
    'AI-1A': 30, 'AI-1B': 30, 'AI-2A': 28, 'AI-2B': 28,
    'AI-3A': 25, 'AI-3B': 25, 'AI-4A': 20, 'AI-4B': 20,
    'SE-1A': 32, 'SE-1B': 32, 'SE-2A': 30, 'SE-2B': 30,
    'SE-3A': 27, 'SE-3B': 27, 'SE-4A': 22, 'SE-4B': 22,
}

# Lab subjects (prefer lab rooms) - 1 per department
LAB_SUBJECTS = ['CS105', 'AI105', 'SE105']

# Define teacher-subject assignments (which teacher can teach which subject)
# FURTHER OPTIMIZED for 5 subjects (4 lectures + 1 lab) per department
TEACHER_SUBJECT_ASSIGNMENT = {
    'BSCS': {
        'T001': ['CS102', 'CS105'],  # Ahmed Hassan - Data Structures & Programming Lab
        'T002': ['CS103', 'CS105'],  # Fatima Khan - Database & Programming Lab
        'T003': ['CS104', 'CS105'],  # Muhammad Ali - Web Development & Lab
        'T004': ['CS105', 'CS101'],  # Ayesha Malik - Programming & Intro
        'T005': ['CS101', 'CS102'],  # Hassan Ahmed - CS Fundamentals & DS
    },
    'BSAI': {
        'T006': ['AI102', 'AI105'],  # Imran Hussain - ML & Lab
        'T007': ['AI103', 'AI105'],  # Zainab Nasir - Deep Learning & Lab
        'T008': ['AI104', 'AI105'],  # Bilal Khan - NLP & Lab
        'T009': ['AI101', 'AI105'],  # Hira Faisal - AI Fundamentals & Lab
        'T010': ['AI102', 'AI103'],  # Mustafa Ali - ML & DL
    },
    'BSSE': {
        'T011': ['SE101', 'SE105'],  # Qadir Hassan - Architecture & Lab
        'T012': ['SE102', 'SE105'],  # Sana Ahmed - Design Patterns & Lab
        'T013': ['SE103', 'SE105'],  # Usman Ali - Testing & Lab
        'T014': ['SE104', 'SE105'],  # Layla Khan - DevOps & Lab
        'T015': ['SE101', 'SE102'],  # Viqar Ahmed - SE Principles & Patterns
    }
}

# Print confirmation of data loaded
if __name__ == "__main__":
    print("=" * 60)
    print("AI TIMETABLE SCHEDULER - DATA MODULE")
    print("=" * 60)
    print(f"\nDepartments loaded: {len(DEPARTMENTS)}")
    print(f"Total sections: {sum(len(dept['sections']) for dept in DEPARTMENTS.values())}")
    print(f"Total subjects: {sum(len(SUBJECTS[dept]) for dept in SUBJECTS)}")
    print(f"Total teachers: {sum(len(TEACHERS[dept]) for dept in TEACHERS)}")
    print(f"Total lecture rooms: {len(LECTURE_ROOMS)}")
    print(f"Total lab rooms: {len(LAB_ROOMS)}")
    print(f"Time slots available: {len(TIME_SLOTS)}")
    print(f"Days available: {len(DAYS_OF_WEEK)}")
    print("\nData module ready for scheduling!")
    print("=" * 60)
