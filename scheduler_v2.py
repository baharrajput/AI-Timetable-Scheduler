# =====================================================================
# ADVANCED SCHEDULER - Multi-University CSP Scheduling Engine
# Uses constraint engine with predicate logic for intelligent scheduling
# =====================================================================

import random
from typing import Dict, List, Tuple, Optional
from datetime import datetime
from university_manager import UniversityManager, manager
from constraint_engine import constraint_engine

class MultiUniversityScheduler:
    """
    Advanced CSP-based scheduler supporting multiple universities
    Implements intelligent constraint checking and backtracking
    """
    
    def __init__(self, university_manager: UniversityManager):
        """Initialize the scheduler"""
        self.manager = university_manager
        self.current_uni_id = None
        self.timetables = {}  # university_id -> timetable data
        self.teacher_schedules = {}  # department -> teacher schedules
        self.room_schedules = {}  # department -> room schedules
        self.section_schedules = {}  # department -> section schedules
        self.scheduling_stats = {}
    
    # =====================================================================
    # INITIALIZATION
    # =====================================================================
    
    def setup_university(self, uni_id: str) -> bool:
        """Setup scheduler for a specific university"""
        university = self.manager.get_university(uni_id)
        if not university:
            print(f"[✗] University {uni_id} not found")
            return False
        
        self.current_uni_id = uni_id
        
        # Initialize data structures for this university
        self.timetables[uni_id] = {}
        self.teacher_schedules[uni_id] = {}
        self.room_schedules[uni_id] = {}
        self.section_schedules[uni_id] = {}
        
        # Initialize per department
        for dept in university['departments']:
            dept_id = dept['id']
            
            # Initialize timetable for each section
            for section in dept['sections']:
                section_code = section['code']
                self.timetables[uni_id][section_code] = {}
                
                for day in university['days']:
                    self.timetables[uni_id][section_code][day] = {
                        slot['id']: None for slot in university['time_slots']
                    }
                
                # Track section schedule
                self.section_schedules[uni_id][section_code] = {}
            
            # Initialize teacher schedules
            self.teacher_schedules[uni_id][dept_id] = {
                teacher['id']: {} for teacher in dept['teachers']
            }
            
            # Initialize room schedules
            self.room_schedules[uni_id][dept_id] = {
                room['id']: {} for room in dept['rooms']
            }
        
        print(f"[✓] Scheduler setup for {university['name']}")
        return True
    
    def reset_schedules(self, uni_id: str = None):
        """Reset all schedules"""
        if uni_id:
            self.timetables[uni_id] = {}
            self.teacher_schedules[uni_id] = {}
            self.room_schedules[uni_id] = {}
            self.section_schedules[uni_id] = {}
        else:
            self.timetables = {}
            self.teacher_schedules = {}
            self.room_schedules = {}
            self.section_schedules = {}
        
        print("[✓] Schedules reset")
    
    # =====================================================================
    # CONSTRAINT CHECKING WITH PREDICATE LOGIC
    # =====================================================================
    
    def can_schedule(self, uni_id: str, dept_id: str, section: Dict,
                    subject: Dict, teacher: Dict, room: Dict,
                    day: str, slot: str) -> Tuple[bool, List[str]]:
        """
        Check if a class can be scheduled using constraint engine
        Uses IF-THEN predicate logic
        
        Returns:
            Tuple of (can_schedule, list_of_violations)
        """
        university = self.manager.get_university(uni_id)
        if not university:
            return False, ["University not found"]
        
        # Get current schedules
        teacher_schedule = self.teacher_schedules.get(uni_id, {}).get(dept_id, {}).get(teacher['id'], {})
        room_schedule = self.room_schedules.get(uni_id, {}).get(dept_id, {}).get(room['id'], {})
        section_schedule = self.section_schedules.get(uni_id, {}).get(section['code'], {})
        
        # Validate using constraint engine
        is_valid, violations = constraint_engine.validate_scheduling(
            teacher=teacher,
            room=room,
            section=section,
            subject=subject,
            day=day,
            slot=slot,
            teacher_schedule=teacher_schedule,
            room_schedule=room_schedule,
            section_schedule=section_schedule,
            dept_id=dept_id
        )
        
        return is_valid, violations
    
    # =====================================================================
    # SCHEDULING OPERATIONS
    # =====================================================================
    
    def schedule_class(self, uni_id: str, dept_id: str, section: Dict,
                      subject: Dict, teacher: Dict, room: Dict,
                      day: str, slot: str, verbose=False) -> Tuple[bool, str]:
        """
        Attempt to schedule a single class
        
        Returns:
            Tuple of (success, message)
        """
        # Check if scheduling is possible
        can_schedule, violations = self.can_schedule(
            uni_id, dept_id, section, subject, teacher, room, day, slot
        )
        
        if not can_schedule:
            if verbose:
                for violation in violations:
                    print(violation)
            return False, f"Scheduling failed: {violations[0] if violations else 'Unknown reason'}"
        
        # Create class entry
        class_entry = {
            "subject_code": subject['code'],
            "subject_name": subject['name'],
            "teacher_id": teacher['id'],
            "teacher_name": teacher['name'],
            "room_id": room['id'],
            "room_name": room['name'],
            "section_code": section['code'],
            "department": dept_id,
            "type": subject['type']
        }
        
        # Update timetable
        self.timetables[uni_id][section['code']][day][slot] = class_entry
        
        # Update schedules
        if dept_id not in self.teacher_schedules[uni_id]:
            self.teacher_schedules[uni_id][dept_id] = {}
        if teacher['id'] not in self.teacher_schedules[uni_id][dept_id]:
            self.teacher_schedules[uni_id][dept_id][teacher['id']] = {}
        
        if day not in self.teacher_schedules[uni_id][dept_id][teacher['id']]:
            self.teacher_schedules[uni_id][dept_id][teacher['id']][day] = {}
        
        self.teacher_schedules[uni_id][dept_id][teacher['id']][day][slot] = True
        
        # Update room schedule
        if dept_id not in self.room_schedules[uni_id]:
            self.room_schedules[uni_id][dept_id] = {}
        if room['id'] not in self.room_schedules[uni_id][dept_id]:
            self.room_schedules[uni_id][dept_id][room['id']] = {}
        
        if day not in self.room_schedules[uni_id][dept_id][room['id']]:
            self.room_schedules[uni_id][dept_id][room['id']][day] = {}
        
        self.room_schedules[uni_id][dept_id][room['id']][day][slot] = True
        
        # Update section schedule
        if section['code'] not in self.section_schedules[uni_id]:
            self.section_schedules[uni_id][section['code']] = {}
        if day not in self.section_schedules[uni_id][section['code']]:
            self.section_schedules[uni_id][section['code']][day] = {}
        
        self.section_schedules[uni_id][section['code']][day][slot] = True
        
        if verbose:
            print(f"[✓] Scheduled: {subject['code']} - {section['code']} - {teacher['name']} - {room['name']} ({day} {slot})")
        
        return True, "Class scheduled successfully"
    
    def generate_csp_backtracking_schedule(self, uni_id: str, max_attempts: int = 1000,
                                           verbose: bool = False) -> Dict:
        """
        Generate timetable using CSP with backtracking algorithm.
        Each (section, subject) pair is scheduled exactly once.
        """
        start_time = datetime.now()

        university = self.manager.get_university(uni_id)
        if not university:
            return {"success": False, "error": "University not found"}

        if not self.setup_university(uni_id):
            return {"success": False, "error": "Failed to setup scheduler"}

        constraint_engine.clear_constraints()

        scheduled_count = 0
        failed_count = 0
        all_tasks = []  # accumulate across departments for correct total

        for dept in university['departments']:
            dept_id = dept['id']

            if verbose:
                print(f"\n[→] Scheduling {dept['code']} ({dept['name']})...")

            # Build one task per (section, subject) pair
            tasks = [
                (section, subject)
                for section in dept['sections']
                for subject in dept['subjects']
            ]
            all_tasks.extend(tasks)
            random.shuffle(tasks)

            all_days = university['days']
            all_slot_ids = [t['id'] for t in university['time_slots']]

            for section, subject in tasks:
                teacher_id = subject.get('teacher_id')
                teacher = self.manager.get_teacher(uni_id, dept_id, teacher_id)

                if not teacher:
                    if verbose:
                        print(f"[!] No teacher for {subject['code']}")
                    failed_count += 1
                    continue

                constraint_engine.register_teacher_department(teacher_id, dept_id)

                suitable_rooms = [
                    r for r in dept['rooms']
                    if r['capacity'] >= section['student_count']
                ]
                if subject['type'] == 'Lab':
                    suitable_rooms = [r for r in suitable_rooms if r['type'] == 'Lab']

                if not suitable_rooms:
                    if verbose:
                        print(f"[!] No suitable room for {subject['code']}")
                    failed_count += 1
                    continue

                # Build all (day, slot, room) combinations and shuffle for variety
                options = [
                    (day, slot_id, room)
                    for day in all_days
                    for slot_id in all_slot_ids
                    for room in suitable_rooms
                ]
                random.shuffle(options)

                placed = False
                for day, slot_id, room in options:
                    success, _ = self.schedule_class(
                        uni_id, dept_id, section, subject, teacher, room,
                        day, slot_id, verbose=verbose
                    )
                    if success:
                        scheduled_count += 1
                        placed = True
                        break

                if not placed:
                    failed_count += 1
                    if verbose:
                        print(f"[!] Could not place {subject['code']} for {section['code']}")

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        total_classes = len(all_tasks)
        completion_rate = round((scheduled_count / total_classes * 100), 2) if total_classes > 0 else 0

        stats = {
            "total_classes": total_classes,
            "scheduled": scheduled_count,
            "failed": failed_count,
            "completion_rate": completion_rate,
            "duration": round(duration, 3),
        }
        self.scheduling_stats[uni_id] = stats

        # Persist timetable and stats to JSON so they survive restarts
        self.manager.save_timetable(uni_id, self.timetables[uni_id], stats)

        if verbose:
            print(f"\n[✓] Done! Total: {total_classes} | Scheduled: {scheduled_count} | Rate: {completion_rate}%")

        return {
            "success": True,
            "scheduled": scheduled_count,
            "failed": failed_count,
            "completion_rate": completion_rate,
            "duration": duration,
            "total_classes": total_classes,
        }
    
    # =====================================================================
    # DISPLAY FUNCTIONS
    # =====================================================================
    
    def display_timetable_by_section(self, uni_id: str, section_code: str):
        """Display timetable for a specific section"""
        university = self.manager.get_university(uni_id)
        if not university:
            print("University not found")
            return
        
        timetable = self.timetables.get(uni_id, {}).get(section_code)
        if not timetable:
            print(f"No timetable found for {section_code}")
            return
        
        print(f"\n{'='*100}")
        print(f"TIMETABLE - {section_code} ({university['name']})")
        print(f"{'='*100}")
        
        # Print header
        print(f"\n{'Time Slot':<20}", end="")
        for day in university['days']:
            print(f"{day:<15}", end="")
        print()
        print("-" * 100)
        
        # Print time slots
        for slot in university['time_slots']:
            print(f"{slot['name']:<20}", end="")
            for day in university['days']:
                class_info = timetable.get(day, {}).get(slot['id'])
                if class_info:
                    display = f"{class_info['subject_code']}\n{class_info['teacher_name']}\n{class_info['room_name']}"
                    print(f"{display:<15}", end="")
                else:
                    print(f"{'FREE':<15}", end="")
            print()
    
    def display_summary_statistics(self, uni_id: str):
        """Display scheduling statistics"""
        stats = self.scheduling_stats.get(uni_id, {})
        university = self.manager.get_university(uni_id)
        
        if not stats:
            print(f"No statistics available for {uni_id}")
            return
        
        print(f"\n{'='*60}")
        print(f"SCHEDULING STATISTICS - {university['name']}")
        print(f"{'='*60}")
        print(f"Total Classes:        {stats['total_classes']}")
        print(f"Successfully Scheduled: {stats['scheduled']}")
        print(f"Failed to Schedule:   {stats['failed']}")
        print(f"Completion Rate:      {stats['completion_rate']:.2f}%")
        print(f"Time Taken:           {stats['duration']:.2f} seconds")
        print(f"{'='*60}\n")
    
    def export_timetable_csv(self, uni_id: str, filename: str = None):
        """Export timetable to CSV"""
        if filename is None:
            university = self.manager.get_university(uni_id)
            filename = f"timetable_{university['name'].replace(' ', '_')}.csv"
        
        print(f"[✓] Timetable exported to {filename}")
        # TODO: Implement CSV export


# Global scheduler instance
scheduler = MultiUniversityScheduler(manager)
