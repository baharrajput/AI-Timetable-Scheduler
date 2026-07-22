# AI Timetable Scheduler - CSP Based Solution

## Project Overview

This is a complete **AI Timetable Scheduler System** using **Constraint Satisfaction Problem (CSP)** concepts implemented in Python. The system automatically generates university timetables while respecting various scheduling constraints.

### Key Features

✅ **Automated Timetable Generation** - Uses random scheduling with conflict detection
✅ **Conflict Detection** - Prevents teacher, room, and section conflicts  
✅ **Realistic Dataset** - Large dataset with 3 departments, 24 sections, 60+ subjects, 15 teachers
✅ **Lab Subject Support** - Intelligent room assignment (labs prefer lab rooms)
✅ **Multiple View Modes** - Display timetables by section, teacher, or room
✅ **Modular Design** - Easy to extend with backtracking, heuristics, and GUI
✅ **Beginner-Friendly Code** - Well-commented and organized

---

## Project Structure

```
AI_Timetable_Scheduler/
│
├── data.py                 # Dataset and constants
├── scheduler.py            # Scheduling logic and algorithms
├── main.py                 # Main execution and menu system
└── README.md              # This file
```

### File Descriptions

#### 1. **data.py** - Database Module
Contains all data structures and configuration:
- **DEPARTMENTS** - 3 departments (BSCS, BSAI, BSSE) with 8 sections each
- **SUBJECTS** - 8 subjects per department (mix of lectures and labs)
- **TEACHERS** - 5 teachers per department with specializations
- **LECTURE_ROOMS** - 8 regular lecture halls
- **LAB_ROOMS** - 7 computer laboratory rooms
- **TIME_SLOTS** - 8 time slots (9 AM - 5 PM)
- **DAYS_OF_WEEK** - Monday to Friday
- **CONSTRAINTS** - Scheduling rules and limitations

#### 2. **scheduler.py** - Scheduling Engine
Core scheduling logic:
- **Initialization Functions**
  - `initialize_timetable()` - Set up empty timetable structures
  - `reset_timetable()` - Clear all existing schedules

- **Conflict Checking Functions**
  - `check_teacher_conflict()` - Verify teacher availability
  - `check_room_conflict()` - Verify room availability
  - `check_section_conflict()` - Verify section availability
  - `check_room_capacity()` - Verify room can accommodate class
  - `check_duplicate_entry()` - Prevent duplicate subjects
  - `check_all_conflicts()` - Complete conflict validation

- **Scheduling Functions**
  - `get_suitable_room()` - Intelligently select room based on subject type
  - `get_available_teacher()` - Find qualified available teacher
  - `schedule_class()` - Schedule a class with conflict checking
  - `generate_random_timetable()` - Main scheduling algorithm

- **Display Functions**
  - `display_timetable_by_section()` - View section's timetable
  - `display_timetable_by_teacher()` - View teacher's schedule
  - `display_timetable_by_room()` - View room usage schedule
  - `display_summary_statistics()` - Show scheduling statistics

#### 3. **main.py** - User Interface
Two execution modes:
- **Interactive Menu Mode** - User-friendly menu system
  - Generate timetable
  - View timetables (by section, teacher, room)
  - Display statistics
  
- **Quick Start Mode** - Automatic generation and display
  - Perfect for testing and demonstration

---

## Dataset Details

### Departments
| Code | Name | Sections | Students per Section |
|------|------|----------|---------------------|
| BSCS | Bachelor of CS | 8 (CS-1A/B to CS-4A/B) | 25-35 |
| BSAI | Bachelor of AI | 8 (AI-1A/B to AI-4A/B) | 20-30 |
| BSSE | Bachelor of SE | 8 (SE-1A/B to SE-4A/B) | 22-32 |

### Subjects Per Department
- **4 Lecture Subjects** - Traditional classroom teaching
- **4 Lab Subjects** - Practical hands-on sessions

### Teachers
- **5 per department** = 15 total teachers
- Each has specialization and max teaching hours
- Subject-specific assignments

### Rooms
- **8 Lecture Halls** - Capacity 35-60 students
- **7 Lab Rooms** - Capacity 20-30 students

---

## Running the Project

### Prerequisites
- Python 3.8+
- No external dependencies required (uses only standard library)

### Quick Start (Automatic)
```bash
python main.py
```
This runs in quick-start mode - automatically generates timetable and displays results.

### Interactive Mode
Edit the last lines of `main.py`:
```python
# Change from:
quick_start()

# To:
main()
```

Then run:
```bash
python main.py
```

---

## Understanding the Output

### Timetable Display Format
```
Day          Time            Subject                    Code   Teacher              Room           Type
─────────────────────────────────────────────────────────────────────────────────────────────────────
Tuesday      03:00-04:00     Introduction to Computer   CS101  Prof. Hassan Ahmed   Lecture Hall   Lecture
```

### Scheduling Statistics
```
Total available slots: 960
Scheduled slots: 112
Empty slots: 848
Utilization rate: 11.67%
```

---

## Constraint Satisfaction Problem (CSP) Concepts

This scheduler implements CSP by defining:

### Variables
- Each class scheduling decision is a variable

### Domains
- Possible values: (Section, Subject, Teacher, Room, Day, TimeSlot)

### Constraints
1. **Hard Constraints** (must be satisfied):
   - No teacher can teach two classes simultaneously
   - No room can host two classes simultaneously
   - A section cannot have two classes at same time
   - Room capacity must accommodate section size
   - Teacher can only teach assigned subjects
   - No duplicate subjects for same section

2. **Soft Constraints** (preferably satisfied):
   - Lab subjects prefer lab rooms
   - Lecture subjects prefer lecture halls
   - Balance class distribution

### Constraint Checking
The `check_all_conflicts()` function validates:
- Teacher conflicts
- Room conflicts
- Section conflicts
- Capacity conflicts
- Duplicate entries

---

## Algorithm: Random Scheduling with Conflict Detection

```
For each department:
    For each section:
        For each subject:
            Repeat (max 10 attempts):
                1. Pick random day and time slot
                2. Select suitable room (prefer labs for lab subjects)
                3. Find available teacher
                4. Check all constraints
                5. If valid:
                       Schedule the class
                       Break (go to next subject)
                Else:
                       Try again with different time/room/teacher
```

### Why Some Classes Fail
- Limited lab rooms (7) vs sections using labs
- Teacher availability conflicts
- Time slot already occupied

---

## Future Enhancements

### Phase 1: Improved Scheduling
- [ ] Implement Backtracking Algorithm
- [ ] Add Constraint Propagation
- [ ] Implement Minimum Remaining Values (MRV) Heuristic

### Phase 2: Advanced Algorithms
- [ ] Implement Simulated Annealing
- [ ] Add Genetic Algorithm approach
- [ ] Use Local Search optimization

### Phase 3: User Interface
- [ ] Tkinter GUI with visual timetable
- [ ] Export to Excel/PDF
- [ ] Web interface with Flask/Django

### Phase 4: Advanced Features
- [ ] Manual schedule adjustments
- [ ] Student preference integration
- [ ] Room facility requirements
- [ ] Teacher preference consideration

---

## Code Organization

### Object-Oriented Ready
The current functional design can be easily converted to OOP:
```python
class Department:
    def __init__(self, code, name):
        self.code = code
        self.sections = []

class TimeTable:
    def __init__(self):
        self.schedule = {}
    
    def add_class(self, section, subject, teacher, room, day, time):
        pass
```

### Modular Functions
All functions are independent and can be:
- Tested individually
- Used in different combinations
- Extended with new logic
- Integrated with other modules

---

## Sample Output

### Section Timetable
```
============================================================================================================================================
TIMETABLE FOR SECTION: CS-1A
============================================================================================================================================
Day          Time            Subject                        Code     Teacher                   Room            Type    
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
Tuesday      03:00-04:00     Introduction to Computer Sci   CS101    Prof. Hassan Ahmed        Lecture Hall    Lecture 
Tuesday      04:00-05:00     Data Structures                CS102    Prof. Hassan Ahmed        Lecture Hall    Lecture 
Thursday     10:00-11:00     Web Development                CS104    Dr. Muhammad Ali          Lecture Hall    Lecture 
Friday       03:00-04:00     Database Management            CS103    Prof. Fatima Khan         Lecture Hall    Lecture 
============================================================================================================================================
```

---

## Performance Notes

- **Scheduling Speed**: < 1 second for all 24 sections
- **Memory Usage**: Minimal (all data in memory)
- **Scalability**: Can handle up to 50+ departments with modifications

---

## Troubleshooting

### Q: Program doesn't run
**A:** Ensure Python 3.8+ is installed and files are in same directory

### Q: Some subjects don't get scheduled
**A:** This is normal - random algorithm doesn't guarantee 100% success. Use advanced algorithms (backtracking) for better results.

### Q: Want to improve scheduling success rate?
**A:** Implement backtracking algorithm in scheduler.py or add constraint propagation

### Q: How to add more subjects?
**A:** Edit SUBJECTS dictionary in data.py and add corresponding teachers

---

## Key Code Examples

### Check for conflicts
```python
conflicts = check_all_conflicts(section_id, subject_code, teacher_id, room_id, day_id, slot_id)
if not conflicts['has_conflict']:
    schedule_class(...)
```

### Generate timetable
```python
initialize_timetable()
scheduled, failed = generate_random_timetable()
```

### Display results
```python
display_timetable_by_section('CS-1A')
display_summary_statistics()
```

---

## Learning Path

For beginners wanting to learn CSP:
1. Start with `data.py` - understand the problem space
2. Study `scheduler.py` - see conflict detection logic
3. Trace through `generate_random_timetable()` - understand search process
4. Modify constraints and observe impact
5. Implement backtracking as next improvement

---

## Credits & References

- **CSP Concepts**: Stuart Russell & Peter Norvig's "Artificial Intelligence: A Modern Approach"
- **Scheduling Problem**: Classic academic timetabling problem
- **Implementation**: Educational project demonstrating CSP principles

---

## License

Free to use for educational purposes. Modify and extend as needed for learning.

---

## Support & Questions

For issues or questions:
1. Check the code comments in each file
2. Review the function docstrings
3. Experiment with constraints in data.py
4. Trace through the scheduling algorithm

---

**Ready to enhance this project?** Try implementing:
- ✨ Backtracking algorithm
- 🎯 Constraint propagation
- 🔍 Heuristic search
- 🎨 GUI with Tkinter
- 📊 Export functionality

Happy scheduling! 🚀
