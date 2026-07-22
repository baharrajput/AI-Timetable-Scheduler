# =====================================================================
# MAIN - Multi-University AI Timetable Scheduler
# Complete system with university management and CSP scheduling
# =====================================================================

from university_manager import manager
from scheduler_v2 import scheduler
from constraint_engine import constraint_engine
import sys

class MainMenu:
    """Main application menu and workflow"""
    
    def __init__(self):
        self.manager = manager
        self.scheduler = scheduler
        self.running = True
    
    # =====================================================================
    # MAIN MENU
    # =====================================================================
    
    def display_main_menu(self):
        """Display main menu"""
        print("\n" + "="*70)
        print("AI TIMETABLE SCHEDULER - MULTI-UNIVERSITY SYSTEM")
        print("="*70)
        print("\n1. View Existing University")
        print("2. Create New University")
        print("3. Manage University (Add Departments, Teachers, Rooms, Subjects)")
        print("4. Generate Timetable (CSP Backtracking)")
        print("5. Display Timetable")
        print("6. Display Statistics")
        print("7. Export Timetable")
        print("8. Exit")
        print("\n" + "="*70)
    
    def run_main_menu(self):
        """Run main menu loop"""
        while self.running:
            self.display_main_menu()
            choice = input("Enter your choice (1-8): ").strip()
            
            if choice == '1':
                self.view_university_menu()
            elif choice == '2':
                self.create_university_menu()
            elif choice == '3':
                self.manage_university_menu()
            elif choice == '4':
                self.generate_timetable_menu()
            elif choice == '5':
                self.display_timetable_menu()
            elif choice == '6':
                self.display_statistics_menu()
            elif choice == '7':
                self.export_timetable_menu()
            elif choice == '8':
                print("\n[✓] Thank you for using AI Timetable Scheduler!")
                self.running = False
            else:
                print("[✗] Invalid choice!")
    
    # =====================================================================
    # UNIVERSITY MANAGEMENT
    # =====================================================================
    
    def view_university_menu(self):
        """View existing universities"""
        universities = self.manager.list_universities()
        
        if not universities:
            print("\n[!] No universities found. Create one first!")
            return
        
        print("\n" + "="*70)
        print("AVAILABLE UNIVERSITIES")
        print("="*70)
        
        for i, uni in enumerate(universities, 1):
            summary = self.manager.get_university_summary(uni['id'])
            print(f"\n{i}. {uni['name']} ({uni['city']})")
            print(f"   ID: {uni['id']}")
            print(f"   Departments: {summary['departments']} | "
                  f"Sections: {summary['sections']} | "
                  f"Teachers: {summary['teachers']} | "
                  f"Rooms: {summary['rooms']}")
        
        print("\n" + "="*70)
        
        # Select university
        uni_id = input("\nEnter University ID to select (or press Enter to go back): ").strip()
        if uni_id:
            uni = self.manager.get_university(uni_id)
            if uni:
                self.manager.select_university(uni_id)
                self.view_university_details(uni_id)
            else:
                print("[✗] University not found!")
    
    def view_university_details(self, uni_id: str):
        """View details of a university"""
        university = self.manager.get_university(uni_id)
        if not university:
            return
        
        print("\n" + "="*70)
        print(f"UNIVERSITY: {university['name']}")
        print("="*70)
        
        for dept in university['departments']:
            print(f"\n[{dept['code']}] {dept['name']}")
            print(f"    Building: {dept['building']}")
            print(f"    Sections: {len(dept['sections'])} - {', '.join([s['code'] for s in dept['sections']])}")
            print(f"    Teachers: {len(dept['teachers'])}")
            print(f"    Rooms: {len(dept['rooms'])}")
            print(f"    Subjects: {len(dept['subjects'])}")
    
    def create_university_menu(self):
        """Create a new university"""
        print("\n" + "="*70)
        print("CREATE NEW UNIVERSITY")
        print("="*70)
        
        name = input("\nEnter University Name: ").strip()
        if not name:
            print("[✗] University name cannot be empty!")
            return
        
        city = input("Enter City: ").strip()
        if not city:
            print("[✗] City cannot be empty!")
            return
        
        uni_id = self.manager.create_university(name, city)
        
        print(f"\n[✓] University created successfully!")
        print(f"University ID: {uni_id}")
        
        # Ask to add departments
        add_dept = input("\nDo you want to add departments now? (y/n): ").strip().lower()
        if add_dept == 'y':
            self.add_departments_menu(uni_id)
    
    # =====================================================================
    # DEPARTMENT MANAGEMENT
    # =====================================================================
    
    def manage_university_menu(self):
        """Manage university (add departments, teachers, etc.)"""
        # Select university first
        universities = self.manager.list_universities()
        if not universities:
            print("\n[!] No universities found!")
            return
        
        print("\n" + "="*70)
        print("SELECT UNIVERSITY TO MANAGE")
        print("="*70)
        
        for i, uni in enumerate(universities, 1):
            print(f"{i}. {uni['name']} ({uni['city']})")
        
        uni_index = input("\nEnter choice (or press Enter to go back): ").strip()
        if not uni_index:
            return
        
        try:
            uni = universities[int(uni_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        # Management submenu
        while True:
            print("\n" + "="*70)
            print(f"MANAGE: {uni['name']}")
            print("="*70)
            print("1. Add Department")
            print("2. Add Section to Department")
            print("3. Add Teacher to Department")
            print("4. Add Room to Department")
            print("5. Add Subject to Department")
            print("6. View Department Details")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter choice: ").strip()
            
            if choice == '1':
                self.add_department_menu(uni['id'])
            elif choice == '2':
                self.add_section_menu(uni['id'])
            elif choice == '3':
                self.add_teacher_menu(uni['id'])
            elif choice == '4':
                self.add_room_menu(uni['id'])
            elif choice == '5':
                self.add_subject_menu(uni['id'])
            elif choice == '6':
                self.view_university_details(uni['id'])
            elif choice == '7':
                break
            else:
                print("[✗] Invalid choice!")
    
    def add_department_menu(self, uni_id: str):
        """Add department to university"""
        print("\n" + "="*70)
        print("ADD DEPARTMENT")
        print("="*70)
        
        dept_code = input("Enter Department Code (e.g., CS, SE): ").strip().upper()
        dept_name = input("Enter Department Name: ").strip()
        building = input("Enter Building Name: ").strip()
        
        if not (dept_code and dept_name and building):
            print("[✗] All fields are required!")
            return
        
        dept_id = self.manager.add_department(uni_id, dept_code, dept_name, building)
        if dept_id:
            print(f"\n[✓] Department '{dept_code}' added successfully!")
    
    def add_section_menu(self, uni_id: str):
        """Add section to department"""
        # Select department
        depts = self.manager.list_departments(uni_id)
        if not depts:
            print("\n[!] No departments found!")
            return
        
        print("\nSelect Department:")
        for i, dept in enumerate(depts, 1):
            print(f"{i}. {dept['code']} - {dept['name']}")
        
        dept_index = input("\nEnter choice: ").strip()
        try:
            dept = depts[int(dept_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        section_code = input("Enter Section Code (e.g., CS-1A): ").strip().upper()
        student_count = input("Enter Number of Students: ").strip()
        
        try:
            student_count = int(student_count)
        except ValueError:
            print("[✗] Student count must be a number!")
            return
        
        if self.manager.add_section(uni_id, dept['id'], section_code, student_count):
            print(f"[✓] Section '{section_code}' added!")
    
    def add_teacher_menu(self, uni_id: str):
        """Add teacher to department"""
        depts = self.manager.list_departments(uni_id)
        if not depts:
            print("\n[!] No departments found!")
            return
        
        print("\nSelect Department:")
        for i, dept in enumerate(depts, 1):
            print(f"{i}. {dept['code']} - {dept['name']}")
        
        dept_index = input("\nEnter choice: ").strip()
        try:
            dept = depts[int(dept_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        teacher_name = input("Enter Teacher Name: ").strip()
        specialization = input("Enter Specialization: ").strip()
        max_hours = input("Enter Max Teaching Hours: ").strip()
        
        try:
            max_hours = int(max_hours)
        except ValueError:
            print("[✗] Max hours must be a number!")
            return
        
        if self.manager.add_teacher(uni_id, dept['id'], teacher_name, specialization, max_hours):
            print(f"[✓] Teacher '{teacher_name}' added!")
    
    def add_room_menu(self, uni_id: str):
        """Add room to department"""
        depts = self.manager.list_departments(uni_id)
        if not depts:
            print("\n[!] No departments found!")
            return
        
        print("\nSelect Department:")
        for i, dept in enumerate(depts, 1):
            print(f"{i}. {dept['code']} - {dept['name']}")
        
        dept_index = input("\nEnter choice: ").strip()
        try:
            dept = depts[int(dept_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        room_code = input("Enter Room Code (e.g., CS101): ").strip().upper()
        room_name = input("Enter Room Name: ").strip()
        capacity = input("Enter Room Capacity: ").strip()
        
        print("\nRoom Type:")
        print("1. Lecture Hall")
        print("2. Laboratory")
        
        room_type_choice = input("Enter choice: ").strip()
        room_type = "Lecture" if room_type_choice == "1" else "Lab"
        
        try:
            capacity = int(capacity)
        except ValueError:
            print("[✗] Capacity must be a number!")
            return
        
        if self.manager.add_room(uni_id, dept['id'], room_code, room_name, capacity, room_type):
            print(f"[✓] Room '{room_code}' added!")
    
    def add_subject_menu(self, uni_id: str):
        """Add subject to department"""
        depts = self.manager.list_departments(uni_id)
        if not depts:
            print("\n[!] No departments found!")
            return
        
        print("\nSelect Department:")
        for i, dept in enumerate(depts, 1):
            print(f"{i}. {dept['code']} - {dept['name']}")
        
        dept_index = input("\nEnter choice: ").strip()
        try:
            dept = depts[int(dept_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        subject_code = input("Enter Subject Code (e.g., CS101): ").strip().upper()
        subject_name = input("Enter Subject Name: ").strip()
        
        print("\nSubject Type:")
        print("1. Lecture")
        print("2. Lab")
        
        type_choice = input("Enter choice: ").strip()
        subject_type = "Lecture" if type_choice == "1" else "Lab"
        
        credits = input("Enter Credits: ").strip()
        
        try:
            credits = int(credits)
        except ValueError:
            print("[✗] Credits must be a number!")
            return
        
        # Select teacher
        teachers = self.manager.list_teachers(uni_id, dept['id'])
        if not teachers:
            print("[!] No teachers in this department!")
            return
        
        print("\nSelect Teacher:")
        for i, teacher in enumerate(teachers, 1):
            print(f"{i}. {teacher['name']} ({teacher['specialization']})")
        
        teacher_index = input("\nEnter choice: ").strip()
        try:
            teacher = teachers[int(teacher_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        if self.manager.add_subject(uni_id, dept['id'], subject_code, subject_name,
                                    subject_type, credits, teacher['id']):
            print(f"[✓] Subject '{subject_code}' assigned to {teacher['name']}!")
    
    def add_departments_menu(self, uni_id: str):
        """Add multiple departments in wizard mode"""
        print("\n" + "="*70)
        print("ADD DEPARTMENTS")
        print("="*70)
        
        while True:
            self.add_department_menu(uni_id)
            
            add_more = input("\nAdd another department? (y/n): ").strip().lower()
            if add_more != 'y':
                break
    
    # =====================================================================
    # SCHEDULING OPERATIONS
    # =====================================================================
    
    def generate_timetable_menu(self):
        """Generate timetable for selected university"""
        universities = self.manager.list_universities()
        if not universities:
            print("\n[!] No universities found!")
            return
        
        print("\n" + "="*70)
        print("SELECT UNIVERSITY FOR SCHEDULING")
        print("="*70)
        
        for i, uni in enumerate(universities, 1):
            print(f"{i}. {uni['name']} ({uni['city']})")
        
        uni_index = input("\nEnter choice: ").strip()
        
        try:
            uni = universities[int(uni_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        print(f"\n[→] Generating timetable for {uni['name']}...")
        print("[*] Using CSP Backtracking Algorithm with Constraint Engine...")
        
        result = self.scheduler.generate_csp_backtracking_schedule(
            uni['id'], verbose=True
        )
        
        if result['success']:
            print("\n[✓] Timetable generated successfully!")
        else:
            print(f"\n[✗] Error: {result.get('error', 'Unknown error')}")
    
    def display_timetable_menu(self):
        """Display generated timetable"""
        universities = self.manager.list_universities()
        if not universities:
            print("\n[!] No universities found!")
            return
        
        uni = universities[0]  # Use first university
        
        depts = self.manager.list_departments(uni['id'])
        if not depts:
            print("\n[!] No departments found!")
            return
        
        print("\nSelect Department:")
        for i, dept in enumerate(depts, 1):
            print(f"{i}. {dept['code']} - {dept['name']}")
        
        dept_index = input("\nEnter choice: ").strip()
        try:
            dept = depts[int(dept_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        sections = self.manager.list_sections(uni['id'], dept['id'])
        if not sections:
            print("\n[!] No sections found!")
            return
        
        print("\nSelect Section:")
        for i, section in enumerate(sections, 1):
            print(f"{i}. {section['code']} ({section['student_count']} students)")
        
        section_index = input("\nEnter choice: ").strip()
        try:
            section = sections[int(section_index) - 1]
        except (ValueError, IndexError):
            print("[✗] Invalid choice!")
            return
        
        self.scheduler.display_timetable_by_section(uni['id'], section['code'])
    
    def display_statistics_menu(self):
        """Display scheduling statistics"""
        universities = self.manager.list_universities()
        if not universities:
            print("\n[!] No universities found!")
            return
        
        uni = universities[0]
        self.scheduler.display_summary_statistics(uni['id'])
    
    def export_timetable_menu(self):
        """Export timetable to CSV"""
        print("\n[*] Export functionality coming soon!")


def main():
    """Main entry point"""
    menu = MainMenu()
    menu.run_main_menu()


if __name__ == "__main__":
    main()
