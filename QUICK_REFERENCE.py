# =====================================================================
# QUICK REFERENCE GUIDE - AI TIMETABLE SCHEDULER
# =====================================================================

# IMPORTANT: This file shows common usage patterns and quick examples
# Copy and paste code snippets into Python console to test features

# =====================================================================
# QUICK SETUP
# =====================================================================

# In Python console or script:
from scheduler import *
from data import *

# Initialize the system
initialize_timetable()


# =====================================================================
# EXAMPLE 1: Generate Basic Timetable
# =====================================================================

scheduled, failed = generate_random_timetable()
print(f"Scheduled: {scheduled}, Failed: {failed}")


# =====================================================================
# EXAMPLE 2: Display Timetable for Specific Section
# =====================================================================

# View CS-1A section timetable
display_timetable_by_section('CS-1A')

# View AI-2B section timetable
display_timetable_by_section('AI-2B')

# View SE-3A section timetable
display_timetable_by_section('SE-3A')


# =====================================================================
# EXAMPLE 3: Display Teacher Schedule
# =====================================================================

# View teacher T001 (Dr. Ahmed Hassan) schedule
display_timetable_by_teacher('T001')

# View teacher T006 (Dr. Imran Hussain) schedule
display_timetable_by_teacher('T006')


# =====================================================================
# EXAMPLE 4: Display Room Usage
# =====================================================================

# View LR101 (Lecture Hall 101) schedule
display_timetable_by_room('LR101')

# View LAB01 (Computer Lab 01) schedule
display_timetable_by_room('LAB01')


# =====================================================================
# EXAMPLE 5: Check Statistics
# =====================================================================

display_summary_statistics()


# =====================================================================
# EXAMPLE 6: Manually Check Conflicts
# =====================================================================

# Check if teacher T001 has conflict on Monday (D1) at slot TS1
has_conflict = check_teacher_conflict('T001', 'D1', 'TS1')
print(f"Teacher T001 conflict on Mon at 9 AM: {has_conflict}")

# Check if room LR101 is occupied on Friday (D5) at 3 PM (TS6)
room_conflict = check_room_conflict('LR101', 'D5', 'TS6')
print(f"Room LR101 conflict on Fri at 3 PM: {room_conflict}")


# =====================================================================
# EXAMPLE 7: Get Suitable Room for Subject
# =====================================================================

# Get lab room for CS105 (Programming Lab) for CS-1A
room = get_suitable_room('CS105', 'CS-1A')
print(f"Suitable room for CS105: {room}")

# Get lecture room for CS101 for CS-1A
room = get_suitable_room('CS101', 'CS-1A')
print(f"Suitable room for CS101: {room}")


# =====================================================================
# EXAMPLE 8: Find Available Teacher
# =====================================================================

# Find available teacher for CS101 on Monday morning
teacher = get_available_teacher('CS-1A', 'CS101', 'D1', 'TS1')
print(f"Available teacher for CS101: {teacher}")


# =====================================================================
# EXAMPLE 9: Schedule a Class Manually
# =====================================================================

# Manually schedule a class
success = schedule_class(
    section_id='CS-1A',
    subject_code='CS101',
    teacher_id='T001',
    room_id='LR101',
    day_id='D1',
    slot_id='TS1'
)
print(f"Class scheduled: {success}")


# =====================================================================
# EXAMPLE 10: Check All Conflicts for a Decision
# =====================================================================

# Complete conflict check before scheduling
conflicts = check_all_conflicts(
    section_id='CS-1A',
    subject_code='CS102',
    teacher_id='T001',
    room_id='LR101',
    day_id='D2',
    slot_id='TS2'
)

print(f"Conflicts: {conflicts}")
if not conflicts['has_conflict']:
    print("✓ Safe to schedule!")
else:
    if conflicts['teacher_conflict']:
        print("✗ Teacher has conflict")
    if conflicts['room_conflict']:
        print("✗ Room has conflict")
    if conflicts['duplicate_entry']:
        print("✗ Subject already scheduled for section")


# =====================================================================
# EXAMPLE 11: Reset and Re-generate
# =====================================================================

# Clear all schedules
reset_timetable()

# Generate new schedule
generate_random_timetable()


# =====================================================================
# EXAMPLE 12: List All Sections
# =====================================================================

for dept in DEPARTMENTS:
    print(f"\n{dept}:")
    for section in DEPARTMENTS[dept]['sections']:
        print(f"  - {section}")


# =====================================================================
# EXAMPLE 13: List All Teachers
# =====================================================================

for dept in TEACHERS:
    print(f"\n{dept}:")
    for teacher in TEACHERS[dept]:
        print(f"  - {teacher['id']}: {teacher['name']}")


# =====================================================================
# EXAMPLE 14: List All Rooms
# =====================================================================

print("Lecture Rooms:")
for room in LECTURE_ROOMS:
    print(f"  - {room['id']}: {room['name']} (Cap: {room['capacity']})")

print("\nLab Rooms:")
for room in LAB_ROOMS:
    print(f"  - {room['id']}: {room['name']} (Cap: {room['capacity']})")


# =====================================================================
# EXAMPLE 15: Access Raw Timetable Data
# =====================================================================

# Access timetable dictionary directly
# Structure: timetable[section][day][slot]

# Get class info for CS-1A on Monday (D1) at 9 AM (TS1)
class_info = timetable['CS-1A']['D1']['TS1']
print(f"Class info: {class_info}")

# Iterate through all scheduled classes
for section in timetable:
    for day_id in timetable[section]:
        for slot_id in timetable[section][day_id]:
            class_info = timetable[section][day_id][slot_id]
            if class_info:
                print(f"{section} - {day_id} - {slot_id}: {class_info['subject_name']}")


# =====================================================================
# EXAMPLE 16: Count Scheduled Classes
# =====================================================================

count = 0
for section in timetable:
    for day_id in timetable[section]:
        for slot_id in timetable[section][day_id]:
            if timetable[section][day_id][slot_id]:
                count += 1

print(f"Total scheduled classes: {count}")


# =====================================================================
# EXAMPLE 17: Find Classes for a Teacher
# =====================================================================

teacher_id = 'T001'
classes = []

for section in timetable:
    for day_id in timetable[section]:
        for slot_id in timetable[section][day_id]:
            class_info = timetable[section][day_id][slot_id]
            if class_info and class_info.get('teacher_id') == teacher_id:
                classes.append((section, day_id, slot_id, class_info))

print(f"\nTeacher {teacher_id} teaches {len(classes)} classes:")
for section, day_id, slot_id, info in classes:
    print(f"  {section}: {info['subject_name']}")


# =====================================================================
# EXAMPLE 18: Find Conflicts for a Teacher
# =====================================================================

def find_teacher_conflicts(teacher_id):
    """Find back-to-back classes without breaks"""
    classes = []
    
    for section in timetable:
        for day_id in timetable[section]:
            for slot_id in timetable[section][day_id]:
                class_info = timetable[section][day_id][slot_id]
                if class_info and class_info.get('teacher_id') == teacher_id:
                    classes.append((day_id, slot_id, section))
    
    return classes

# Find teacher T001's conflicts
conflicts = find_teacher_conflicts('T001')
print(f"Teacher T001 has {len(conflicts)} classes")


# =====================================================================
# EXAMPLE 19: Room Utilization Analysis
# =====================================================================

def analyze_room_usage(room_id):
    """Analyze how much a room is used"""
    usage_count = 0
    
    for section in timetable:
        for day_id in timetable[section]:
            for slot_id in timetable[section][day_id]:
                class_info = timetable[section][day_id][slot_id]
                if class_info and class_info.get('room_id') == room_id:
                    usage_count += 1
    
    return usage_count

usage = analyze_room_usage('LR101')
print(f"Room LR101 is used for {usage} classes")


# =====================================================================
# EXAMPLE 20: Check Lab Subject Distribution
# =====================================================================

def check_lab_rooms_usage():
    """Verify lab subjects are in lab rooms"""
    for section in timetable:
        for day_id in timetable[section]:
            for slot_id in timetable[section][day_id]:
                class_info = timetable[section][day_id][slot_id]
                if class_info:
                    subject_code = class_info.get('subject_code')
                    room_id = class_info.get('room_id')
                    
                    # Check if lab subject in correct room
                    if subject_code in LAB_SUBJECTS:
                        if 'LAB' in room_id:
                            print(f"✓ {subject_code} in lab room {room_id}")
                        else:
                            print(f"✗ {subject_code} in lecture room {room_id}")

check_lab_rooms_usage()


# =====================================================================
# QUICK TIPS
# =====================================================================

"""
🎯 QUICK TIPS:

1. Run from main.py for interactive menu:
   python main.py

2. To modify dataset:
   Edit data.py and adjust DEPARTMENTS, SUBJECTS, TEACHERS, ROOMS

3. To improve scheduling:
   Implement backtracking in scheduler.py

4. To debug conflicts:
   Use print_all_conflicts() before scheduling

5. To test modifications:
   Use quick_start() or interactive menu

6. To integrate with GUI:
   Import functions from scheduler.py into Tkinter app

7. Constraint-related issues:
   Adjust CONSTRAINTS dictionary in data.py
"""

print("Quick Reference Guide Loaded!")
print("Copy and paste examples above to test different features.")
