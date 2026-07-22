# =====================================================================
# UNIVERSITY MANAGER - Multi-University Support System
# Handles university data management, CRUD operations, and persistence
# =====================================================================

import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any

class UniversityManager:
    """
    Manages multiple universities and their configurations.
    Handles university CRUD operations, departments, rooms, teachers, etc.
    """
    
    DATA_FILE = "universities.json"
    
    def __init__(self):
        """Initialize the university manager"""
        self.universities = {}
        self.current_university_id = None
        self.load_universities()
    
    def load_universities(self):
        """Load universities from JSON file"""
        try:
            if os.path.exists(self.DATA_FILE):
                with open(self.DATA_FILE, 'r') as f:
                    data = json.load(f)
                    self.universities = {uni['id']: uni for uni in data.get('universities', [])}
                    self._normalize_sections()
                    print(f"[✓] Loaded {len(self.universities)} universities")
            else:
                self.universities = {}
                print("[!] No universities found. Create a new one.")
        except Exception as e:
            print(f"[✗] Error loading universities: {e}")
            self.universities = {}

    def _normalize_sections(self):
        """Convert legacy string sections to dict format"""
        changed = False
        for uni in self.universities.values():
            for dept in uni.get('departments', []):
                normalized = []
                for s in dept.get('sections', []):
                    if isinstance(s, str):
                        normalized.append({"code": s, "student_count": 30})
                        changed = True
                    else:
                        normalized.append(s)
                dept['sections'] = normalized
        if changed:
            self.save_universities()
    
    def save_universities(self):
        """Save all universities to JSON file"""
        try:
            data = {'universities': list(self.universities.values())}
            with open(self.DATA_FILE, 'w') as f:
                json.dump(data, f, indent=2)
            print("[✓] Universities saved successfully")
        except Exception as e:
            print(f"[✗] Error saving universities: {e}")
    
    # =====================================================================
    # UNIVERSITY OPERATIONS
    # =====================================================================
    
    def create_university(self, name: str, city: str) -> str:
        """
        Create a new university
        
        Args:
            name: University name
            city: City location
            
        Returns:
            University ID
        """
        uni_id = f"uni_{len(self.universities) + 1:03d}"
        
        university = {
            "id": uni_id,
            "name": name,
            "city": city,
            "established": datetime.now().year,
            "created_at": datetime.now().isoformat(),
            "departments": [],
            "time_slots": self._get_default_time_slots(),
            "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        }
        
        self.universities[uni_id] = university
        self.save_universities()
        print(f"[✓] University '{name}' created with ID: {uni_id}")
        return uni_id
    
    def get_university(self, uni_id: str) -> Optional[Dict]:
        """Get university by ID"""
        return self.universities.get(uni_id)
    
    def list_universities(self) -> List[Dict]:
        """Get all universities"""
        return list(self.universities.values())
    
    def delete_university(self, uni_id: str) -> bool:
        """Delete a university"""
        if uni_id in self.universities:
            del self.universities[uni_id]
            self.save_universities()
            print(f"[✓] University {uni_id} deleted")
            return True
        return False
    
    def select_university(self, uni_id: str) -> bool:
        """Select current working university"""
        if uni_id in self.universities:
            self.current_university_id = uni_id
            print(f"[✓] Selected university: {self.universities[uni_id]['name']}")
            return True
        print(f"[✗] University {uni_id} not found")
        return False
    
    # =====================================================================
    # DEPARTMENT OPERATIONS
    # =====================================================================
    
    def add_department(self, uni_id: str, dept_code: str, dept_name: str, 
                       building: str) -> str:
        """
        Add a department to a university
        
        Args:
            uni_id: University ID
            dept_code: Department code (e.g., 'CS', 'SE')
            dept_name: Full department name
            building: Building name
            
        Returns:
            Department ID
        """
        university = self.get_university(uni_id)
        if not university:
            return None
        
        dept_id = f"dept_{len(university['departments']) + 1:03d}"
        
        department = {
            "id": dept_id,
            "code": dept_code,
            "name": dept_name,
            "building": building,
            "sections": [],
            "teachers": [],
            "rooms": [],
            "subjects": []
        }
        
        university['departments'].append(department)
        self.save_universities()
        print(f"[✓] Department '{dept_code}' added to {university['name']}")
        return dept_id
    
    def get_department(self, uni_id: str, dept_id: str) -> Optional[Dict]:
        """Get department from university"""
        university = self.get_university(uni_id)
        if university:
            for dept in university['departments']:
                if dept['id'] == dept_id:
                    return dept
        return None
    
    def list_departments(self, uni_id: str) -> List[Dict]:
        """List all departments in a university"""
        university = self.get_university(uni_id)
        return university['departments'] if university else []
    
    # =====================================================================
    # SECTION OPERATIONS
    # =====================================================================
    
    def add_section(self, uni_id: str, dept_id: str, section_code: str, 
                    student_count: int) -> bool:
        """Add a section to a department"""
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        
        section = {
            "code": section_code,
            "student_count": student_count
        }
        
        dept['sections'].append(section)
        self.save_universities()
        print(f"[✓] Section '{section_code}' added")
        return True
    
    def list_sections(self, uni_id: str, dept_id: str) -> List[Dict]:
        """List all sections in a department"""
        dept = self.get_department(uni_id, dept_id)
        return dept['sections'] if dept else []
    
    # =====================================================================
    # TEACHER OPERATIONS
    # =====================================================================
    
    def add_teacher(self, uni_id: str, dept_id: str, teacher_name: str,
                    specialization: str, max_hours: int) -> bool:
        """Add a teacher to a department"""
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        
        teacher_id = f"T{len(dept['teachers']) + 1:03d}"
        
        teacher = {
            "id": teacher_id,
            "name": teacher_name,
            "specialization": specialization,
            "max_hours": max_hours,
            "department": dept_id
        }
        
        dept['teachers'].append(teacher)
        self.save_universities()
        print(f"[✓] Teacher '{teacher_name}' added to {dept['code']}")
        return True
    
    def list_teachers(self, uni_id: str, dept_id: str) -> List[Dict]:
        """List all teachers in a department"""
        dept = self.get_department(uni_id, dept_id)
        return dept['teachers'] if dept else []
    
    def get_teacher(self, uni_id: str, dept_id: str, teacher_id: str) -> Optional[Dict]:
        """Get a specific teacher"""
        dept = self.get_department(uni_id, dept_id)
        if dept:
            for teacher in dept['teachers']:
                if teacher['id'] == teacher_id:
                    return teacher
        return None
    
    # =====================================================================
    # ROOM OPERATIONS
    # =====================================================================
    
    def add_room(self, uni_id: str, dept_id: str, room_code: str, 
                 room_name: str, capacity: int, room_type: str) -> bool:
        """
        Add a room to a department
        
        Args:
            uni_id: University ID
            dept_id: Department ID
            room_code: Room code (e.g., 'CS101')
            room_name: Full room name
            capacity: Student capacity
            room_type: 'Lecture' or 'Lab'
            
        Returns:
            True if successful
        """
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        
        room = {
            "id": room_code,
            "name": room_name,
            "building": dept['building'],
            "capacity": capacity,
            "type": room_type,
            "department": dept_id
        }
        
        dept['rooms'].append(room)
        self.save_universities()
        print(f"[✓] Room '{room_code}' ({room_type}) added to {dept['code']}")
        return True
    
    def list_rooms(self, uni_id: str, dept_id: str) -> List[Dict]:
        """List all rooms in a department"""
        dept = self.get_department(uni_id, dept_id)
        return dept['rooms'] if dept else []
    
    def get_room(self, uni_id: str, dept_id: str, room_id: str) -> Optional[Dict]:
        """Get a specific room"""
        dept = self.get_department(uni_id, dept_id)
        if dept:
            for room in dept['rooms']:
                if room['id'] == room_id:
                    return room
        return None
    
    # =====================================================================
    # SUBJECT OPERATIONS
    # =====================================================================
    
    def add_subject(self, uni_id: str, dept_id: str, subject_code: str,
                    subject_name: str, subject_type: str, credits: int,
                    teacher_id: str) -> bool:
        """
        Add a subject to a department
        
        Args:
            uni_id: University ID
            dept_id: Department ID
            subject_code: Subject code
            subject_name: Subject name
            subject_type: 'Lecture' or 'Lab'
            credits: Credit hours
            teacher_id: Assigned teacher ID
            
        Returns:
            True if successful
        """
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        
        # Verify teacher exists in this department
        teacher = self.get_teacher(uni_id, dept_id, teacher_id)
        if not teacher:
            print(f"[✗] Teacher {teacher_id} not found in {dept['code']}")
            return False
        
        subject = {
            "code": subject_code,
            "name": subject_name,
            "type": subject_type,
            "credits": credits,
            "teacher_id": teacher_id,
            "department": dept_id
        }
        
        dept['subjects'].append(subject)
        self.save_universities()
        print(f"[✓] Subject '{subject_code}' assigned to {teacher['name']}")
        return True
    
    def list_subjects(self, uni_id: str, dept_id: str) -> List[Dict]:
        """List all subjects in a department"""
        dept = self.get_department(uni_id, dept_id)
        return dept['subjects'] if dept else []
    
    # =====================================================================
    # UTILITY METHODS
    # =====================================================================
    
    def _get_default_time_slots(self) -> List[Dict]:
        """Get default time slots"""
        return [
            {"id": "T1", "name": "09:00 - 10:30"},
            {"id": "T2", "name": "10:30 - 12:00"},
            {"id": "T3", "name": "12:00 - 01:30"},
            {"id": "T4", "name": "02:00 - 03:30"},
            {"id": "T5", "name": "03:30 - 05:00"}
        ]
    
    # =====================================================================
    # UPDATE / DELETE OPERATIONS
    # =====================================================================

    def update_department(self, uni_id: str, dept_id: str, code: str,
                          name: str, building: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        dept['code']     = code.upper().strip()
        dept['name']     = name.strip()
        dept['building'] = building.strip()
        self.save_universities()
        return True

    def delete_department(self, uni_id: str, dept_id: str) -> bool:
        uni = self.get_university(uni_id)
        if not uni:
            return False
        uni['departments'] = [d for d in uni['departments'] if d['id'] != dept_id]
        self.save_universities()
        return True

    def update_teacher(self, uni_id: str, dept_id: str, teacher_id: str,
                       name: str, specialization: str, max_hours: int) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        for t in dept['teachers']:
            if t['id'] == teacher_id:
                t['name']           = name.strip()
                t['specialization'] = specialization.strip()
                t['max_hours']      = max_hours
                self.save_universities()
                return True
        return False

    def delete_teacher(self, uni_id: str, dept_id: str, teacher_id: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        dept['teachers'] = [t for t in dept['teachers'] if t['id'] != teacher_id]
        self.save_universities()
        return True

    def update_room(self, uni_id: str, dept_id: str, room_id: str,
                    name: str, capacity: int, room_type: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        for r in dept['rooms']:
            if r['id'] == room_id:
                r['name']     = name.strip()
                r['capacity'] = capacity
                r['type']     = room_type
                self.save_universities()
                return True
        return False

    def delete_room(self, uni_id: str, dept_id: str, room_id: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        dept['rooms'] = [r for r in dept['rooms'] if r['id'] != room_id]
        self.save_universities()
        return True

    def update_section(self, uni_id: str, dept_id: str, old_code: str,
                       new_code: str, student_count: int) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        for s in dept['sections']:
            if s['code'] == old_code:
                s['code']          = new_code.upper().strip()
                s['student_count'] = student_count
                self.save_universities()
                return True
        return False

    def delete_section(self, uni_id: str, dept_id: str, section_code: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        dept['sections'] = [s for s in dept['sections'] if s['code'] != section_code]
        self.save_universities()
        return True

    def update_subject(self, uni_id: str, dept_id: str, subject_code: str,
                       name: str, stype: str, credits: int, teacher_id: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        for s in dept['subjects']:
            if s['code'] == subject_code:
                s['name']       = name.strip()
                s['type']       = stype
                s['credits']    = credits
                s['teacher_id'] = teacher_id
                self.save_universities()
                return True
        return False

    def delete_subject(self, uni_id: str, dept_id: str, subject_code: str) -> bool:
        dept = self.get_department(uni_id, dept_id)
        if not dept:
            return False
        dept['subjects'] = [s for s in dept['subjects'] if s['code'] != subject_code]
        self.save_universities()
        return True

    def delete_university(self, uni_id: str) -> bool:
        if uni_id in self.universities:
            del self.universities[uni_id]
            self.save_universities()
            return True
        return False

    def save_timetable(self, uni_id: str, timetable: Dict, stats: Dict = None) -> bool:
        """Save generated timetable into the university record"""
        university = self.get_university(uni_id)
        if not university:
            return False
        university['timetable'] = timetable
        if stats:
            university['scheduling_stats'] = stats
        self.save_universities()
        return True

    def get_timetable(self, uni_id: str) -> Optional[Dict]:
        """Retrieve saved timetable for a university"""
        university = self.get_university(uni_id)
        if university:
            return university.get('timetable', {})
        return None

    def get_scheduling_stats(self, uni_id: str) -> Optional[Dict]:
        """Retrieve scheduling statistics for a university"""
        university = self.get_university(uni_id)
        if university:
            return university.get('scheduling_stats', {})
        return None

    def get_university_summary(self, uni_id: str) -> Dict:
        """Get a summary of a university"""
        university = self.get_university(uni_id)
        if not university:
            return None
        
        total_depts = len(university['departments'])
        total_sections = sum(len(d['sections']) for d in university['departments'])
        total_teachers = sum(len(d['teachers']) for d in university['departments'])
        total_rooms = sum(len(d['rooms']) for d in university['departments'])
        total_subjects = sum(len(d['subjects']) for d in university['departments'])
        
        return {
            "university_name": university['name'],
            "city": university['city'],
            "departments": total_depts,
            "sections": total_sections,
            "teachers": total_teachers,
            "rooms": total_rooms,
            "subjects": total_subjects
        }


# Global manager instance
manager = UniversityManager()
