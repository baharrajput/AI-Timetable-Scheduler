# =====================================================================
# CONSTRAINT ENGINE - Intelligent Constraint Checking System
# Uses predicate logic (IF-THEN rules) for smart conflict detection
# =====================================================================

from typing import Dict, List, Tuple, Optional, Any
from enum import Enum

class ConstraintType(Enum):
    """Constraint types"""
    HARD = "hard"      # Must be satisfied
    SOFT = "soft"      # Should be satisfied


class Predicate:
    """Base class for constraint predicates"""
    
    def evaluate(self) -> bool:
        """Evaluate if constraint is satisfied"""
        raise NotImplementedError


class DepartmentIsolationPredicate(Predicate):
    """
    IF a teacher is assigned to department X
    THEN that teacher can ONLY use rooms in department X
    """
    
    def __init__(self, teacher: Dict, assigned_dept: str, requested_dept: str):
        self.teacher = teacher
        self.assigned_dept = assigned_dept
        self.requested_dept = requested_dept
    
    def evaluate(self) -> bool:
        """Check if teacher is using room from correct department"""
        return self.assigned_dept == self.requested_dept
    
    def __str__(self):
        return f"DeptIsolation: {self.teacher['name']} in {self.assigned_dept} cannot use {self.requested_dept} room"


class TeacherAvailabilityPredicate(Predicate):
    """
    IF a teacher is already scheduled at a time slot
    THEN they cannot be scheduled at the same time in another class
    """
    
    def __init__(self, teacher: Dict, day: str, slot: str, 
                 existing_schedule: Dict):
        self.teacher = teacher
        self.day = day
        self.slot = slot
        self.existing_schedule = existing_schedule
    
    def evaluate(self) -> bool:
        """Check if teacher is available at given time"""
        # Check if teacher is already assigned at this time
        if self.day in self.existing_schedule:
            if self.slot in self.existing_schedule[self.day]:
                # If value is True/boolean, teacher is already scheduled
                return not self.existing_schedule[self.day][self.slot]
        return True
    
    def __str__(self):
        return f"TeacherAvailable: {self.teacher['name']} at {self.day} {self.slot}"


class RoomCapacityPredicate(Predicate):
    """
    IF students_count > room_capacity
    THEN this room cannot accommodate this section
    """
    
    def __init__(self, room: Dict, section: Dict):
        self.room = room
        self.section = section
    
    def evaluate(self) -> bool:
        """Check if room capacity is sufficient"""
        return self.room['capacity'] >= self.section['student_count']
    
    def __str__(self):
        return f"RoomCapacity: {self.room['name']} capacity {self.room['capacity']} >= {self.section['student_count']} students"


class RoomTypePredicate(Predicate):
    """
    IF subject_type is 'Lab'
    THEN room_type must be 'Lab'
    """
    
    def __init__(self, subject: Dict, room: Dict):
        self.subject = subject
        self.room = room
    
    def evaluate(self) -> bool:
        """Check if room type matches subject type"""
        if self.subject['type'] == 'Lab':
            return self.room['type'] == 'Lab'
        # Lecture subjects can use any room
        return True
    
    def __str__(self):
        return f"RoomType: {self.subject['name']} ({self.subject['type']}) requires {self.room['type']} room"


class SectionConflictPredicate(Predicate):
    """
    IF a section is already scheduled at a time slot
    THEN it cannot be scheduled at the same time again
    """
    
    def __init__(self, section_code: str, day: str, slot: str, 
                 section_schedule: Dict):
        self.section_code = section_code
        self.day = day
        self.slot = slot
        self.section_schedule = section_schedule
    
    def evaluate(self) -> bool:
        """Check if section is available at given time"""
        if self.section_code in self.section_schedule:
            section_days = self.section_schedule[self.section_code]
            if self.day in section_days:
                if self.slot in section_days[self.day]:
                    return False
        return True
    
    def __str__(self):
        return f"SectionAvailable: {self.section_code} at {self.day} {self.slot}"


class RoomConflictPredicate(Predicate):
    """
    IF a room is already scheduled at a time slot
    THEN it cannot be scheduled at the same time for another class
    """
    
    def __init__(self, room_id: str, day: str, slot: str, 
                 room_schedule: Dict):
        self.room_id = room_id
        self.day = day
        self.slot = slot
        self.room_schedule = room_schedule
    
    def evaluate(self) -> bool:
        """Check if room is available at given time"""
        if self.room_id in self.room_schedule:
            room_days = self.room_schedule[self.room_id]
            if self.day in room_days:
                if self.slot in room_days[self.day]:
                    return False
        return True
    
    def __str__(self):
        return f"RoomAvailable: {self.room_id} at {self.day} {self.slot}"


class Constraint:
    """Represents a constraint with an IF-THEN predicate rule"""
    
    def __init__(self, constraint_type: ConstraintType, 
                 predicate: Predicate, error_message: str = None):
        self.type = constraint_type
        self.predicate = predicate
        self.error_message = error_message or str(predicate)
    
    def is_satisfied(self) -> bool:
        """Check if constraint is satisfied"""
        return self.predicate.evaluate()
    
    def get_message(self) -> str:
        """Get constraint error message"""
        return self.error_message


class ConstraintEngine:
    """
    Advanced constraint checking engine using predicate logic
    Validates all CSP constraints during scheduling
    """
    
    def __init__(self):
        """Initialize constraint engine"""
        self.constraints: List[Constraint] = []
        self.violations: List[str] = []
        self.department_assignments: Dict[str, str] = {}  # teacher_id -> dept_id
    
    def add_constraint(self, constraint: Constraint):
        """Add a constraint to the engine"""
        self.constraints.append(constraint)
    
    def clear_constraints(self):
        """Clear all constraints"""
        self.constraints = []
        self.violations = []
    
    def validate_scheduling(self, teacher: Dict, room: Dict, section: Dict,
                           subject: Dict, day: str, slot: str,
                           teacher_schedule: Dict, room_schedule: Dict,
                           section_schedule: Dict, dept_id: str) -> Tuple[bool, List[str]]:
        """
        Validate if a scheduling decision is valid
        
        Args:
            teacher: Teacher dictionary
            room: Room dictionary
            section: Section dictionary
            subject: Subject dictionary
            day: Day ID
            slot: Time slot ID
            teacher_schedule: Existing teacher schedules
            room_schedule: Existing room schedules
            section_schedule: Existing section schedules
            dept_id: Department ID (for isolation check)
            
        Returns:
            Tuple of (is_valid, list_of_violations)
        """
        violations = []
        
        # Constraint 1: Department Isolation
        if room.get('department') != dept_id:
            violation = f"❌ Department Isolation: {teacher['name']} (Dept:{dept_id}) cannot use {room['name']} (Dept:{room.get('department')})"
            violations.append(violation)
        
        # Constraint 2: Room Capacity
        room_cap_predicate = RoomCapacityPredicate(room, section)
        if not room_cap_predicate.evaluate():
            violations.append(f"❌ Room Capacity: {room['name']} capacity {room['capacity']} < {section['student_count']} students")
        
        # Constraint 3: Room Type (Lab vs Lecture)
        room_type_predicate = RoomTypePredicate(subject, room)
        if not room_type_predicate.evaluate():
            violations.append(f"❌ Room Type: {subject['name']} is {subject['type']} but room is {room['type']}")
        
        # Constraint 4: Teacher Availability
        teacher_avail_predicate = TeacherAvailabilityPredicate(
            teacher, day, slot, teacher_schedule
        )
        if not teacher_avail_predicate.evaluate():
            violations.append(f"❌ Teacher Availability: {teacher['name']} already scheduled at {day} {slot}")
        
        # Constraint 5: Room Availability
        room_conflict_predicate = RoomConflictPredicate(
            room['id'], day, slot, room_schedule
        )
        if not room_conflict_predicate.evaluate():
            violations.append(f"❌ Room Conflict: {room['name']} already in use at {day} {slot}")
        
        # Constraint 6: Section Availability
        section_conflict_predicate = SectionConflictPredicate(
            section['code'], day, slot, section_schedule
        )
        if not section_conflict_predicate.evaluate():
            violations.append(f"❌ Section Conflict: {section['code']} already scheduled at {day} {slot}")
        
        is_valid = len(violations) == 0
        return is_valid, violations
    
    def get_violations_summary(self) -> Dict[str, int]:
        """Get summary of constraint violations"""
        summary = {}
        for violation in self.violations:
            violation_type = violation.split(':')[0]
            summary[violation_type] = summary.get(violation_type, 0) + 1
        return summary
    
    def register_teacher_department(self, teacher_id: str, dept_id: str):
        """Register teacher's department for isolation"""
        self.department_assignments[teacher_id] = dept_id
    
    def is_teacher_in_department(self, teacher_id: str, dept_id: str) -> bool:
        """Check if teacher belongs to department"""
        return self.department_assignments.get(teacher_id) == dept_id


# Global constraint engine instance
constraint_engine = ConstraintEngine()
