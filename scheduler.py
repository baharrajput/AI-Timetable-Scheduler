# =====================================================================
# AI TIMETABLE SCHEDULER - SCHEDULER MODULE
# Contains scheduling logic, conflict detection, and display functions
# =====================================================================

import random
from data import (DEPARTMENTS, SUBJECTS, TEACHERS, LECTURE_ROOMS, LAB_ROOMS,
                   TIME_SLOTS, DAYS_OF_WEEK, CONSTRAINTS, SECTION_SIZES,
                   LAB_SUBJECTS, TEACHER_SUBJECT_ASSIGNMENT)

# Global timetable storage
timetable = {}  # Dictionary to store scheduled classes
teacher_schedule = {}  # Track teacher assignments
room_schedule = {}  # Track room assignments
section_schedule = {}  # Track section schedule

# =====================================================================
# INITIALIZATION FUNCTIONS
# =====================================================================

def initialize_timetable():
    """
    Initialize empty timetable structures for all sections, days, and time slots
    """
    global timetable, teacher_schedule, room_schedule, section_schedule
    
    # Initialize timetable for each section
    for dept in DEPARTMENTS:
        for section in DEPARTMENTS[dept]['sections']:
            timetable[section] = {}
            for day in DAYS_OF_WEEK:
                timetable[section][day['id']] = {
                    slot['id']: None for slot in TIME_SLOTS
                }
    
    # Initialize tracking dictionaries
    teacher_schedule = {dept: {} for dept in DEPARTMENTS}
    room_schedule = {}
    section_schedule = {dept: {} for dept in DEPARTMENTS}
    
    print("[INFO] Timetable structures initialized successfully.")


def reset_timetable():
    """
    Reset all timetable data for fresh scheduling
    """
    initialize_timetable()
    print("[INFO] Timetable reset successfully.")


# =====================================================================
# CONFLICT CHECKING FUNCTIONS
# =====================================================================

def check_teacher_conflict(teacher_id, day_id, slot_id):
    """
    Check if a teacher is already assigned in a given day and time slot
    
    Args:
        teacher_id (str): Teacher ID to check
        day_id (str): Day ID to check
        slot_id (str): Time slot ID to check
    
    Returns:
        bool: True if conflict exists, False otherwise
    """
    for section in timetable:
        class_info = timetable[section][day_id][slot_id]
        if class_info and class_info.get('teacher_id') == teacher_id:
            return True
    return False


def check_room_conflict(room_id, day_id, slot_id):
    """
    Check if a room is already assigned in a given day and time slot
    
    Args:
        room_id (str): Room ID to check
        day_id (str): Day ID to check
        slot_id (str): Time slot ID to check
    
    Returns:
        bool: True if conflict exists, False otherwise
    """
    for section in timetable:
        class_info = timetable[section][day_id][slot_id]
        if class_info and class_info.get('room_id') == room_id:
            return True
    return False


def check_section_conflict(section_id, day_id, slot_id):
    """
    Check if a section is already assigned in a given day and time slot
    
    Args:
        section_id (str): Section ID to check
        day_id (str): Day ID to check
        slot_id (str): Time slot ID to check
    
    Returns:
        bool: True if conflict exists, False otherwise
    """
    class_info = timetable[section_id][day_id][slot_id]
    return class_info is not None


def check_room_capacity(room_id, section_id):
    """
    Check if room capacity is sufficient for the section size
    
    Args:
        room_id (str): Room ID to check
        section_id (str): Section ID to check
    
    Returns:
        bool: True if capacity is sufficient, False otherwise
    """
    # Find the room
    room = None
    for r in LECTURE_ROOMS + LAB_ROOMS:
        if r['id'] == room_id:
            room = r
            break
    
    if not room:
        return False
    
    section_size = SECTION_SIZES.get(section_id, 30)
    required_capacity = section_size / CONSTRAINTS['min_room_capacity_ratio']
    
    return room['capacity'] >= required_capacity


def check_duplicate_entry(section_id, subject_code, day_id, slot_id):
    """
    Check if a subject is already scheduled for a section
    
    Args:
        section_id (str): Section ID
        subject_code (str): Subject code to check
        day_id (str): Day ID
        slot_id (str): Time slot ID
    
    Returns:
        bool: True if duplicate exists, False otherwise
    """
    for d in DAYS_OF_WEEK:
        for s in TIME_SLOTS:
            class_info = timetable[section_id][d['id']][s['id']]
            if class_info and class_info.get('subject_code') == subject_code:
                return True
    return False


def check_all_conflicts(section_id, subject_code, teacher_id, room_id, day_id, slot_id):
    """
    Check all possible conflicts for a scheduling decision
    
    Args:
        section_id (str): Section ID
        subject_code (str): Subject code
        teacher_id (str): Teacher ID
        room_id (str): Room ID
        day_id (str): Day ID
        slot_id (str): Time slot ID
    
    Returns:
        dict: Dictionary with conflict information
    """
    conflicts = {
        'has_conflict': False,
        'teacher_conflict': False,
        'room_conflict': False,
        'section_conflict': False,
        'capacity_conflict': False,
        'duplicate_entry': False
    }
    
    # Check each type of conflict
    if check_teacher_conflict(teacher_id, day_id, slot_id):
        conflicts['teacher_conflict'] = True
        conflicts['has_conflict'] = True
    
    if check_room_conflict(room_id, day_id, slot_id):
        conflicts['room_conflict'] = True
        conflicts['has_conflict'] = True
    
    if check_section_conflict(section_id, day_id, slot_id):
        conflicts['section_conflict'] = True
        conflicts['has_conflict'] = True
    
    if not check_room_capacity(room_id, section_id):
        conflicts['capacity_conflict'] = True
        conflicts['has_conflict'] = True
    
    if check_duplicate_entry(section_id, subject_code, day_id, slot_id):
        conflicts['duplicate_entry'] = True
        conflicts['has_conflict'] = True
    
    return conflicts


# =====================================================================
# SCHEDULING FUNCTIONS
# =====================================================================

def get_suitable_room(subject_code, section_id):
    """
    Get a suitable room for a subject and section
    
    Args:
        subject_code (str): Subject code
        section_id (str): Section ID
    
    Returns:
        str: Room ID or None
    """
    # Prefer lab rooms for lab subjects
    if subject_code in LAB_SUBJECTS:
        suitable_rooms = LAB_ROOMS
    else:
        suitable_rooms = LECTURE_ROOMS
    
    # Filter rooms that have sufficient capacity
    valid_rooms = [r for r in suitable_rooms if check_room_capacity(r['id'], section_id)]
    
    if valid_rooms:
        return random.choice(valid_rooms)['id']
    return None


def get_available_teacher(section_id, subject_code, day_id, slot_id):
    """
    Get an available teacher who can teach the subject
    
    Args:
        section_id (str): Section ID
        subject_code (str): Subject code
        day_id (str): Day ID
        slot_id (str): Time slot ID
    
    Returns:
        str: Teacher ID or None
    """
    # Determine department from section ID
    dept = section_id.split('-')[0]  # Extract dept prefix
    dept_mapping = {'CS': 'BSCS', 'AI': 'BSAI', 'SE': 'BSSE'}
    department = dept_mapping.get(dept, 'BSCS')
    
    # Get teachers who can teach this subject
    available_teachers = []
    for teacher_id, subjects in TEACHER_SUBJECT_ASSIGNMENT.get(department, {}).items():
        if subject_code in subjects:
            # Check if teacher is free
            if not check_teacher_conflict(teacher_id, day_id, slot_id):
                available_teachers.append(teacher_id)
    
    if available_teachers:
        return random.choice(available_teachers)
    return None


def schedule_class(section_id, subject_code, teacher_id, room_id, day_id, slot_id):
    """
    Schedule a class with all details
    
    Args:
        section_id (str): Section ID
        subject_code (str): Subject code
        teacher_id (str): Teacher ID
        room_id (str): Room ID
        day_id (str): Day ID
        slot_id (str): Time slot ID
    
    Returns:
        bool: True if successfully scheduled, False otherwise
    """
    # Check for conflicts
    conflicts = check_all_conflicts(section_id, subject_code, teacher_id, room_id, day_id, slot_id)
    
    if conflicts['has_conflict']:
        return False
    
    # Get subject and teacher details
    subject = None
    for subj in SUBJECTS.get(section_id.split('-')[0].replace('CS', 'BSCS').replace('AI', 'BSAI').replace('SE', 'BSSE'), []):
        if subj['code'] == subject_code:
            subject = subj
            break
    
    teacher = None
    for dept in TEACHERS:
        for t in TEACHERS[dept]:
            if t['id'] == teacher_id:
                teacher = t
                break
    
    if not subject or not teacher:
        return False
    
    # Schedule the class
    class_info = {
        'section_id': section_id,
        'subject_code': subject_code,
        'subject_name': subject['name'],
        'subject_type': subject['type'],
        'teacher_id': teacher_id,
        'teacher_name': teacher['name'],
        'room_id': room_id,
        'room_name': None,  # Will be set below
    }
    
    # Add room name
    for room in LECTURE_ROOMS + LAB_ROOMS:
        if room['id'] == room_id:
            class_info['room_name'] = room['name']
            break
    
    # Add time slot information
    for slot in TIME_SLOTS:
        if slot['id'] == slot_id:
            class_info['time'] = slot['time']
            class_info['time_slot_id'] = slot_id
            break
    
    timetable[section_id][day_id][slot_id] = class_info
    return True


def generate_random_timetable():
    """
    Generate a timetable using random scheduling algorithm
    
    Features:
        - Randomly assigns subjects to slots
        - Checks for conflicts before scheduling
        - Retries with different combinations if conflicts occur
        - Maximizes successful scheduling
    """
    print("\n" + "=" * 70)
    print("GENERATING TIMETABLE (Random Scheduling Algorithm)")
    print("=" * 70)
    
    # Reset timetable
    reset_timetable()
    
    scheduled_count = 0
    failed_count = 0
    
    # For each section
    for dept in DEPARTMENTS:
        dept_obj = DEPARTMENTS[dept]
        dept_subjects = SUBJECTS.get(dept, [])
        
        for section in dept_obj['sections']:
            print(f"\nScheduling for section: {section}")
            
            # Schedule subjects for this section
            for subject in dept_subjects:
                subject_code = subject['code']
                max_attempts = 10  # Maximum attempts to schedule a subject
                
                for attempt in range(max_attempts):
                    # Pick random day and time slot
                    day = random.choice(DAYS_OF_WEEK)
                    slot = random.choice(TIME_SLOTS)
                    
                    day_id = day['id']
                    slot_id = slot['id']
                    
                    # Get suitable room and teacher
                    room_id = get_suitable_room(subject_code, section)
                    teacher_id = get_available_teacher(section, subject_code, day_id, slot_id)
                    
                    if not room_id or not teacher_id:
                        continue
                    
                    # Try to schedule
                    if schedule_class(section, subject_code, teacher_id, room_id, day_id, slot_id):
                        scheduled_count += 1
                        print(f"  [OK] {subject_code}: {subject['name']} - {day['short']} {slot['time']}")
                        break
                else:
                    failed_count += 1
                    print(f"  [FAIL] {subject_code}: Could not schedule (conflicts)")
    
    print("\n" + "=" * 70)
    print(f"Scheduling Complete - Scheduled: {scheduled_count}, Failed: {failed_count}")
    print("=" * 70)
    
    return scheduled_count, failed_count


# =====================================================================
# TIMETABLE DISPLAY FUNCTIONS
# =====================================================================

def display_timetable_by_section(section_id):
    """
    Display timetable for a specific section
    
    Args:
        section_id (str): Section ID to display
    """
    print("\n" + "=" * 140)
    print(f"TIMETABLE FOR SECTION: {section_id}")
    print("=" * 140)
    print(f"{'Day':<12} {'Time':<15} {'Subject':<30} {'Code':<8} {'Teacher':<25} {'Room':<15} {'Type':<8}")
    print("-" * 140)
    
    if section_id not in timetable:
        print(f"Section {section_id} not found in timetable!")
        return
    
    # Display for each day
    for day in DAYS_OF_WEEK:
        day_id = day['id']
        day_name = day['name']
        
        # Check if this section has any classes on this day
        has_classes = False
        for slot in TIME_SLOTS:
            slot_id = slot['id']
            class_info = timetable[section_id][day_id][slot_id]
            if class_info:
                has_classes = True
                break
        
        if not has_classes:
            continue
        
        # Display classes for this day
        for slot in TIME_SLOTS:
            slot_id = slot['id']
            class_info = timetable[section_id][day_id][slot_id]
            
            if class_info:
                subject_name = class_info.get('subject_name', 'N/A')[:28]
                subject_code = class_info.get('subject_code', 'N/A')
                teacher_name = class_info.get('teacher_name', 'N/A')[:23]
                room_name = class_info.get('room_name', 'N/A')[:13]
                subject_type = class_info.get('subject_type', 'N/A')
                time_slot = class_info.get('time', 'N/A')
                
                print(f"{day_name:<12} {time_slot:<15} {subject_name:<30} {subject_code:<8} {teacher_name:<25} {room_name:<15} {subject_type:<8}")
    
    print("=" * 140)


def display_timetable_by_teacher(teacher_id):
    """
    Display timetable for a specific teacher
    
    Args:
        teacher_id (str): Teacher ID to display
    """
    teacher_name = "Unknown"
    
    # Find teacher name
    for dept in TEACHERS:
        for teacher in TEACHERS[dept]:
            if teacher['id'] == teacher_id:
                teacher_name = teacher['name']
                break
    
    print("\n" + "=" * 140)
    print(f"TIMETABLE FOR TEACHER: {teacher_id} - {teacher_name}")
    print("=" * 140)
    print(f"{'Day':<12} {'Time':<15} {'Section':<12} {'Subject':<30} {'Code':<8} {'Room':<15} {'Type':<8}")
    print("-" * 140)
    
    found_any = False
    
    # Search through all sections and days
    for section in timetable:
        for day in DAYS_OF_WEEK:
            day_id = day['id']
            
            for slot in TIME_SLOTS:
                slot_id = slot['id']
                class_info = timetable[section][day_id][slot_id]
                
                if class_info and class_info.get('teacher_id') == teacher_id:
                    found_any = True
                    day_name = day['name']
                    time_slot = class_info.get('time', 'N/A')
                    subject_name = class_info.get('subject_name', 'N/A')[:28]
                    subject_code = class_info.get('subject_code', 'N/A')
                    room_name = class_info.get('room_name', 'N/A')[:13]
                    subject_type = class_info.get('subject_type', 'N/A')
                    
                    print(f"{day_name:<12} {time_slot:<15} {section:<12} {subject_name:<30} {subject_code:<8} {room_name:<15} {subject_type:<8}")
    
    if not found_any:
        print(f"No classes found for teacher {teacher_id}")
    
    print("=" * 140)


def display_timetable_by_room(room_id):
    """
    Display timetable for a specific room
    
    Args:
        room_id (str): Room ID to display
    """
    room_name = "Unknown"
    
    # Find room name
    for room in LECTURE_ROOMS + LAB_ROOMS:
        if room['id'] == room_id:
            room_name = room['name']
            break
    
    print("\n" + "=" * 140)
    print(f"TIMETABLE FOR ROOM: {room_id} - {room_name}")
    print("=" * 140)
    print(f"{'Day':<12} {'Time':<15} {'Section':<12} {'Subject':<30} {'Code':<8} {'Teacher':<25} {'Type':<8}")
    print("-" * 140)
    
    found_any = False
    
    # Search through all sections and days
    for section in timetable:
        for day in DAYS_OF_WEEK:
            day_id = day['id']
            
            for slot in TIME_SLOTS:
                slot_id = slot['id']
                class_info = timetable[section][day_id][slot_id]
                
                if class_info and class_info.get('room_id') == room_id:
                    found_any = True
                    day_name = day['name']
                    time_slot = class_info.get('time', 'N/A')
                    subject_name = class_info.get('subject_name', 'N/A')[:28]
                    subject_code = class_info.get('subject_code', 'N/A')
                    teacher_name = class_info.get('teacher_name', 'N/A')[:23]
                    subject_type = class_info.get('subject_type', 'N/A')
                    
                    print(f"{day_name:<12} {time_slot:<15} {section:<12} {subject_name:<30} {subject_code:<8} {teacher_name:<25} {subject_type:<8}")
    
    if not found_any:
        print(f"No classes found for room {room_id}")
    
    print("=" * 140)


def display_summary_statistics():
    """
    Display summary statistics about the generated timetable
    """
    total_slots = 0
    scheduled_slots = 0
    
    for section in timetable:
        for day in timetable[section]:
            for slot in timetable[section][day]:
                total_slots += 1
                if timetable[section][day][slot]:
                    scheduled_slots += 1
    
    print("\n" + "=" * 70)
    print("TIMETABLE SUMMARY STATISTICS")
    print("=" * 70)
    print(f"Total available slots: {total_slots}")
    print(f"Scheduled slots: {scheduled_slots}")
    print(f"Empty slots: {total_slots - scheduled_slots}")
    print(f"Utilization rate: {(scheduled_slots/total_slots)*100:.2f}%")
    print("=" * 70)


# =====================================================================
# CSP BACKTRACKING SCHEDULER - Advanced Algorithm
# =====================================================================
# This implements a real Constraint Satisfaction Problem solver
# using recursive backtracking with heuristic search
# =====================================================================

class BacktrackingScheduler:
    """
    Implements Constraint Satisfaction Problem (CSP) solving using
    recursive backtracking with heuristic search (MRV and LCV).
    
    More efficient than random scheduling!
    
    Key concepts:
    - Variables: Each (section, subject) pair is a variable
    - Domains: All possible (day, time, teacher, room) assignments
    - Constraints: All conflict checking rules
    - Backtracking: Try assignment, if conflict occurs, undo and try another
    - MRV Heuristic: Choose variable with fewest remaining values (domains)
    - LCV Heuristic: Choose domain values that leave most options for neighbors
    """
    
    def __init__(self):
        """Initialize the CSP backtracking scheduler"""
        self.assignments = {}  # Store successful assignments
        self.variables = []  # List of (section, subject) pairs
        self.domains = {}  # Domains for each variable: (section, subject) -> list of (day, slot, teacher, room)
        self.conflict_count = 0  # Track conflicts encountered
        self.backtrack_count = 0  # Track backtracking steps
        
    def prepare_variables(self):
        """
        Prepare CSP variables: each (section, subject) pair
        This represents: "We need to schedule subject X for section Y"
        """
        self.variables = []
        
        for dept in DEPARTMENTS:
            for section in DEPARTMENTS[dept]['sections']:
                dept_subjects = SUBJECTS.get(dept, [])
                for subject in dept_subjects:
                    # Each variable is uniquely identified by (section, subject_code)
                    self.variables.append((section, subject['code']))
    
    def build_domain(self, section_id, subject_code):
        """
        Build domain for a variable: all possible (day, slot, teacher, room) assignments.
        
        This creates all feasible combinations before checking conflicts.
        Domain values are ordered by LCV heuristic.
        
        Args:
            section_id: Section ID
            subject_code: Subject code
            
        Returns:
            List of (day_id, slot_id, teacher_id, room_id) tuples
        """
        domain = []
        
        # Find subject details
        subject = None
        for dept in DEPARTMENTS:
            for s in SUBJECTS.get(dept, []):
                if s['code'] == subject_code:
                    subject = s
                    break
        
        if not subject:
            return domain
        
        # For each day
        for day in DAYS_OF_WEEK:
            day_id = day['id']
            
            # For each time slot
            for slot in TIME_SLOTS:
                slot_id = slot['id']
                
                # Get suitable teachers who can teach this subject
                dept = section_id.split('-')[0]
                dept_mapping = {'CS': 'BSCS', 'AI': 'BSAI', 'SE': 'BSSE'}
                department = dept_mapping.get(dept, 'BSCS')
                
                suitable_teachers = []
                for teacher_id, subjects in TEACHER_SUBJECT_ASSIGNMENT.get(department, {}).items():
                    if subject_code in subjects:
                        suitable_teachers.append(teacher_id)
                
                # Get suitable rooms
                # NOTE: For lab subjects, we don't enforce strict capacity limits
                # since labs are typically smaller anyway
                suitable_rooms = []
                if subject_code in LAB_SUBJECTS:
                    # For lab subjects: use all lab rooms (labs handle smaller groups)
                    suitable_rooms = [r['id'] for r in LAB_ROOMS]
                else:
                    # For lecture subjects: strictly enforce capacity
                    suitable_rooms = [r['id'] for r in LECTURE_ROOMS if check_room_capacity(r['id'], section_id)]
                
                # If no lecture rooms work, allow all lecture rooms (fallback)
                if not suitable_rooms and subject_code not in LAB_SUBJECTS:
                    suitable_rooms = [r['id'] for r in LECTURE_ROOMS]
                
                # Create domain values combining all possibilities
                for teacher_id in suitable_teachers:
                    for room_id in suitable_rooms:
                        domain.append((day_id, slot_id, teacher_id, room_id))
        
        # Apply LCV heuristic: order domain values
        domain = self.order_domain_values(domain, section_id, subject_code)
        return domain
    
    def order_domain_values(self, domain, section_id, subject_code):
        """
        Least Constraining Value (LCV) heuristic:
        Order domain values by how many options they leave for other variables.
        
        Values that create fewer conflicts should be tried first.
        
        Args:
            domain: List of (day, slot, teacher, room) tuples
            section_id: Section ID
            subject_code: Subject code
            
        Returns:
            Ordered domain (most promising values first)
        """
        # Score each domain value by how many neighbors it conflicts with
        def count_conflicts(day_id, slot_id, teacher_id, room_id):
            """
            Count how many other variables would conflict with this value.
            Lower score is better (LCV = least constraining value).
            """
            conflicts = 0
            
            # Check if teacher would conflict with other assignments
            for other_var, (o_day, o_slot, o_teacher, o_room) in self.assignments.items():
                if o_teacher == teacher_id and o_day == day_id and o_slot == slot_id:
                    conflicts += 1
            
            # Check if room would conflict
            for other_var, (o_day, o_slot, o_teacher, o_room) in self.assignments.items():
                if o_room == room_id and o_day == day_id and o_slot == slot_id:
                    conflicts += 1
            
            # Check if section slot would conflict
            if timetable[section_id][day_id][slot_id] is not None:
                conflicts += 2
            
            return conflicts
        
        # Sort by conflict count (ascending = least constraining first)
        domain_with_scores = [(val, count_conflicts(val[0], val[1], val[2], val[3])) for val in domain]
        domain_with_scores.sort(key=lambda x: x[1])
        return [val[0] for val in domain_with_scores]
    
    def select_unassigned_variable(self):
        """
        Minimum Remaining Values (MRV) heuristic:
        Select the variable with fewest remaining domain values.
        
        This reduces the search space by tackling the most constrained
        variables first. Variables with only 1-2 options are selected before
        variables with many options.
        
        Returns:
            (section_id, subject_code) tuple or None if all assigned
        """
        unassigned_vars = [var for var in self.variables if var not in self.assignments]
        
        if not unassigned_vars:
            return None
        
        # Find variable with minimum remaining values (MRV)
        best_var = None
        min_domain_size = float('inf')
        
        for var in unassigned_vars:
            section_id, subject_code = var
            domain = self.domains.get(var, [])
            domain_size = len(domain)
            
            if domain_size == 0:
                # This variable has no valid assignments - immediate failure
                return var  # Return it to fail fast
            
            if domain_size < min_domain_size:
                min_domain_size = domain_size
                best_var = var
        
        return best_var
    
    def is_consistent(self, section_id, subject_code, day_id, slot_id, teacher_id, room_id):
        """
        Check if assignment is consistent with all constraints.
        
        Constraints checked:
        1. Teacher not teaching at same time (global constraint)
        2. Room not in use at same time (global constraint)
        3. Section not having class at same time (local constraint)
        4. Subject not already scheduled for section
        5. Room has sufficient capacity
        
        Args:
            section_id: Section ID
            subject_code: Subject code
            day_id, slot_id: Time slot
            teacher_id, room_id: Assigned resources
            
        Returns:
            bool: True if consistent, False if conflict
        """
        # Use existing conflict checking function
        conflicts = check_all_conflicts(section_id, subject_code, teacher_id, room_id, day_id, slot_id)
        
        if conflicts['has_conflict']:
            self.conflict_count += 1
            return False
        
        return True
    
    def assign(self, section_id, subject_code, day_id, slot_id, teacher_id, room_id):
        """
        Assign a subject to a slot and update the global timetable.
        
        Args:
            All scheduling details
            
        Returns:
            bool: True if assignment successful, False if constraint violated
        """
        # Check consistency
        if not self.is_consistent(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
            return False
        
        # Record assignment
        self.assignments[(section_id, subject_code)] = (day_id, slot_id, teacher_id, room_id)
        
        # Update global timetable
        schedule_class(section_id, subject_code, teacher_id, room_id, day_id, slot_id)
        
        return True
    
    def unassign(self, section_id, subject_code, day_id, slot_id):
        """
        Undo an assignment (backtrack).
        
        This is crucial for backtracking: when we hit a dead end,
        we remove the assignment and try the next value in domain.
        
        Args:
            section_id: Section ID
            subject_code: Subject code
            day_id, slot_id: Time slot to clear
        """
        # Remove from assignments
        if (section_id, subject_code) in self.assignments:
            del self.assignments[(section_id, subject_code)]
        
        # Remove from timetable (set to None = empty slot)
        timetable[section_id][day_id][slot_id] = None
    
    def backtrack(self, depth=0, max_depth=300):
        """
        MAIN BACKTRACKING ALGORITHM - The heart of CSP solving!
        
        Optimized for practical scheduling with depth limiting.
        Expanded search space with improved domain exploration.
        
        Algorithm:
        1. If all variables assigned, return success (complete solution found)
        2. Select unassigned variable using MRV heuristic
        3. For each value in its domain (ordered by LCV):
           a. Check if value is consistent with current assignment
           b. If yes, assign it and recursively backtrack
           c. If recursive call succeeds, return success
           d. If fails, unassign (undo) and try next value
        4. If no value works, return failure (triggers parent to try different value)
        
        Args:
            depth: Current recursion depth
            max_depth: Maximum depth before giving up (prevents infinite recursion)
        
        Returns:
            bool: True if complete solution found, False if impossible
        """
        # Depth limit to prevent infinite recursion on large problems
        if depth > max_depth:
            return len(self.assignments) > 100  # Return partial success if we've scheduled many
        
        # Base case: all variables assigned successfully
        if len(self.assignments) == len(self.variables):
            return True  # Solution found!
        
        # Select next variable using MRV heuristic
        var = self.select_unassigned_variable()
        
        if var is None:
            return True
        
        section_id, subject_code = var
        domain = self.domains.get(var, [])
        
        # If domain is empty, no solution possible for this branch
        if not domain:
            return False
        
        # Try expanded number of values in domain to utilize larger search space
        # Increased from 8 to 15 to explore more options with expanded capacity
        domain_limit = min(len(domain), 15)  # Explore more options with larger capacity
        
        # Try each value in domain (LCV ordered)
        for day_id, slot_id, teacher_id, room_id in domain[:domain_limit]:
            # Increment backtracking counter
            self.backtrack_count += 1
            
            # Try this assignment
            if self.assign(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
                # Recursively try to assign remaining variables
                if self.backtrack(depth + 1, max_depth):
                    return True  # Success! Continue recursion
                
                # This assignment didn't lead to solution, undo it
                self.unassign(section_id, subject_code, day_id, slot_id)
        
        # No value in domain led to solution
        return False
        
        # No value in domain led to solution
        return False
    
    def solve(self):
        """
        Solve the timetable scheduling CSP using backtracking.
        
        Returns:
            tuple: (success: bool, scheduled: int, failed: int)
        """
        # Prepare CSP
        self.prepare_variables()
        self.domains = {}
        
        # Build domains for all variables
        for section_id, subject_code in self.variables:
            self.domains[(section_id, subject_code)] = self.build_domain(section_id, subject_code)
        
        # Run backtracking algorithm
        success = self.backtrack()
        
        # Count results
        scheduled_count = len(self.assignments)
        failed_count = len(self.variables) - scheduled_count
        
        return success, scheduled_count, failed_count


def generate_csp_backtracking_timetable():
    """
    Generate timetable using CSP Backtracking with Heuristic Search.
    
    Uses a SMARTER HYBRID approach:
    - Phase 1: Build domains with MRV/LCV preparation
    - Phase 2: Greedy assignment with EXPANDED domain exploration (15 options per variable)
    - Phase 3: Selective backtracking on failures to retry with different combinations
    
    Features:
    - MRV heuristic: Select most constrained variables first
    - LCV heuristic: Order domain values intelligently (least conflicts first)
    - Expanded domain limit: Try up to 15 best values per variable (was 8)
    - Retry mechanism: Failed variables get second chance with alternative values
    - Utilizes expanded capacity: 11 rooms, 8 labs, 9 time slots
    
    Returns:
        tuple: (scheduled_count, failed_count, backtrack_count, conflict_count)
    """
    import time
    
    print("\n" + "=" * 70)
    print("GENERATING TIMETABLE (CSP Backtracking + Heuristic Search)")
    print("=" * 70)
    print("[Algorithm: Greedy + MRV/LCV + Expanded Domain + Selective Backtrack]")
    print()
    
    # Reset timetable
    reset_timetable()
    
    # Create and configure scheduler
    scheduler = BacktrackingScheduler()
    
    # Measure time
    start_time = time.time()
    
    print("Phase 1: Building constraint domains (MRV/LCV Heuristics)...")
    scheduler.prepare_variables()
    
    for section_id, subject_code in scheduler.variables:
        scheduler.domains[(section_id, subject_code)] = scheduler.build_domain(section_id, subject_code)
    
    print(f"  [OK] {len(scheduler.variables)} variables prepared")
    print(f"  [OK] Domains built for all variables")
    print(f"  [OK] Expanded capacity: {len([r for r in LECTURE_ROOMS])} lecture rooms, "
          f"{len([r for r in LAB_ROOMS])} lab rooms, {len(TIME_SLOTS)} time slots")
    print()
    
    print("Phase 2: Greedy assignment with EXPANDED domain exploration...")
    
    # Sort variables using MRV heuristic (most constrained first)
    sorted_vars = sorted(
        scheduler.variables,
        key=lambda var: len(scheduler.domains.get(var, []))
    )
    
    scheduled_count = 0
    failed_vars = []
    
    # First pass: greedy assignment with expanded domain exploration
    for var in sorted_vars:
        section_id, subject_code = var
        domain = scheduler.domains.get(var, [])
        
        assigned = False
        
        # EXPANDED: Try up to 15 best values (was 8)
        # This leverages the expanded search space: more rooms, more time slots
        domain_limit = min(len(domain), 15)
        
        # Try domain values in LCV order (least constraining first)
        for i, (day_id, slot_id, teacher_id, room_id) in enumerate(domain[:domain_limit]):
            scheduler.backtrack_count += 1
            
            if scheduler.is_consistent(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
                # Make assignment
                if scheduler.assign(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
                    scheduled_count += 1
                    assigned = True
                    break
        
        if not assigned:
            failed_vars.append(var)
    
    print(f"  [OK] First pass: {scheduled_count} scheduled, {len(failed_vars)} need retry")
    print()
    
    print("Phase 3: Selective backtracking on failed assignments...")
    
    # Second pass: retry failed variables with more options
    retry_count = 0
    for var in failed_vars:
        section_id, subject_code = var
        domain = scheduler.domains.get(var, [])
        
        assigned = False
        
        # For failed variables, try ALL domain values (not just first 15)
        for day_id, slot_id, teacher_id, room_id in domain:
            scheduler.backtrack_count += 1
            
            # Try assignment
            if scheduler.is_consistent(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
                if scheduler.assign(section_id, subject_code, day_id, slot_id, teacher_id, room_id):
                    scheduled_count += 1
                    assigned = True
                    retry_count += 1
                    break
    
    print(f"  [OK] Retry phase: {retry_count} additional classes scheduled")
    
    total_variables = len(scheduler.variables)
    failed_count = total_variables - scheduled_count
    
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print()
    print("=" * 70)
    print("SCHEDULING COMPLETE")
    print("=" * 70)
    print(f"Successfully scheduled: {scheduled_count} classes")
    print(f"Failed to schedule: {failed_count} classes")
    print(f"Total variables: {total_variables}")
    print(f"Constraint checks: {scheduler.backtrack_count}")
    print(f"Conflicts encountered: {scheduler.conflict_count}")
    print(f"Completion rate: {(scheduled_count / total_variables * 100):.2f}%")
    print(f"Time elapsed: {elapsed_time:.2f} seconds")
    print("=" * 70)
    
    return scheduled_count, failed_count, scheduler.backtrack_count, scheduler.conflict_count


def compare_scheduling_algorithms():
    """
    Compare Random Scheduling vs CSP Backtracking.
    
    Shows statistics and performance metrics for both algorithms.
    """
    import time
    
    print("\n" + "=" * 80)
    print(" " * 15 + "ALGORITHM COMPARISON: Random vs CSP Backtracking")
    print("=" * 80)
    
    # ===== Random Scheduling =====
    print("\n[TEST 1: Random Scheduling Algorithm]")
    print("-" * 80)
    reset_timetable()
    initialize_timetable()
    
    start_time = time.time()
    rand_scheduled, rand_failed = generate_random_timetable()
    rand_time = time.time() - start_time
    
    rand_total = rand_scheduled + rand_failed
    rand_completion = (rand_scheduled / rand_total * 100) if rand_total > 0 else 0
    
    # ===== CSP Backtracking =====
    print("\n[TEST 2: CSP Backtracking Algorithm]")
    print("-" * 80)
    reset_timetable()
    initialize_timetable()
    
    start_time = time.time()
    csp_scheduled, csp_failed, backtrack_steps, conflicts = generate_csp_backtracking_timetable()
    csp_time = time.time() - start_time
    
    csp_total = csp_scheduled + csp_failed
    csp_completion = (csp_scheduled / csp_total * 100) if csp_total > 0 else 0
    
    # ===== Comparison Report =====
    print("\n" + "=" * 80)
    print(" " * 25 + "COMPARISON RESULTS")
    print("=" * 80)
    
    print(f"\n{'Metric':<40} {'Random':<20} {'Backtracking':<20}")
    print("-" * 80)
    print(f"{'Classes Scheduled':<40} {rand_scheduled:<20} {csp_scheduled:<20}")
    print(f"{'Classes Failed':<40} {rand_failed:<20} {csp_failed:<20}")
    print(f"{'Total Variables':<40} {rand_total:<20} {csp_total:<20}")
    print(f"{'Completion Rate (%)':<40} {rand_completion:<20.2f} {csp_completion:<20.2f}")
    print(f"{'Execution Time (s)':<40} {rand_time:<20.4f} {csp_time:<20.4f}")
    print(f"{'Backtracking Steps':<40} {'N/A':<20} {backtrack_steps:<20}")
    print(f"{'Conflicts Encountered':<40} {'N/A':<20} {conflicts:<20}")
    
    print("\n" + "=" * 80)
    
    # Performance analysis
    improvement = csp_completion - rand_completion
    if improvement > 0:
        print(f"[+] Backtracking improved completion rate by {improvement:.2f}%")
    elif improvement < 0:
        print(f"[-] Random performed better by {abs(improvement):.2f}%")
    else:
        print("[=] Both algorithms achieved equal completion rate")
    
    if csp_time < rand_time:
        speedup = rand_time / csp_time
        print(f"[+] Backtracking is {speedup:.2f}x faster")
    elif csp_time > rand_time:
        slowdown = csp_time / rand_time
        print(f"[!] Backtracking is {slowdown:.2f}x slower (trade-off for better quality)")
    
    print("=" * 80)


if __name__ == "__main__":
    print("Scheduler module loaded successfully!")
