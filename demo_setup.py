# =====================================================================
# DEMO SETUP - Auto-populate sample university data
# Demonstrates multi-university system capabilities
# =====================================================================

from university_manager import manager
from scheduler_v2 import scheduler

def setup_demo_university():
    """Create a complete demo university with sample data"""
    
    print("\n" + "="*70)
    print("SETTING UP DEMO UNIVERSITY")
    print("="*70)
    
    # Create university
    uni_id = manager.create_university("FAST University", "Islamabad")
    
    # =====================================================================
    # COMPUTER SCIENCE DEPARTMENT
    # =====================================================================
    
    print("\n[*] Setting up Computer Science Department...")
    cs_dept_id = manager.add_department(uni_id, "CS", "Computer Science", "CS Building")
    
    # CS Sections
    manager.add_section(uni_id, cs_dept_id, "CS-1A", 30)
    manager.add_section(uni_id, cs_dept_id, "CS-1B", 28)
    manager.add_section(uni_id, cs_dept_id, "CS-2A", 32)
    manager.add_section(uni_id, cs_dept_id, "CS-2B", 29)
    
    # CS Teachers
    manager.add_teacher(uni_id, cs_dept_id, "Dr. Ahmed Hassan", "Data Structures", 24)
    manager.add_teacher(uni_id, cs_dept_id, "Dr. Fatima Khan", "Databases", 22)
    manager.add_teacher(uni_id, cs_dept_id, "Mr. Ali Raza", "Web Development", 20)
    manager.add_teacher(uni_id, cs_dept_id, "Dr. Hira Malik", "AI/ML", 18)
    
    # CS Rooms
    manager.add_room(uni_id, cs_dept_id, "CS101", "Lecture Hall 1", 50, "Lecture")
    manager.add_room(uni_id, cs_dept_id, "CS102", "Lecture Hall 2", 45, "Lecture")
    manager.add_room(uni_id, cs_dept_id, "CS201", "Lab 1", 30, "Lab")
    manager.add_room(uni_id, cs_dept_id, "CS202", "Lab 2", 30, "Lab")
    
    # CS Subjects
    cs_teachers = manager.list_teachers(uni_id, cs_dept_id)
    
    manager.add_subject(uni_id, cs_dept_id, "CS101", "Data Structures", "Lecture", 3, cs_teachers[0]['id'])
    manager.add_subject(uni_id, cs_dept_id, "CS102", "Database Management", "Lecture", 3, cs_teachers[1]['id'])
    manager.add_subject(uni_id, cs_dept_id, "CS103", "Web Development", "Lecture", 3, cs_teachers[2]['id'])
    manager.add_subject(uni_id, cs_dept_id, "CS201", "Programming Lab", "Lab", 2, cs_teachers[0]['id'])
    manager.add_subject(uni_id, cs_dept_id, "CS202", "Database Lab", "Lab", 2, cs_teachers[1]['id'])
    
    # =====================================================================
    # SOFTWARE ENGINEERING DEPARTMENT
    # =====================================================================
    
    print("[*] Setting up Software Engineering Department...")
    se_dept_id = manager.add_department(uni_id, "SE", "Software Engineering", "SE Building")
    
    # SE Sections
    manager.add_section(uni_id, se_dept_id, "SE-1A", 31)
    manager.add_section(uni_id, se_dept_id, "SE-1B", 30)
    manager.add_section(uni_id, se_dept_id, "SE-2A", 33)
    
    # SE Teachers
    manager.add_teacher(uni_id, se_dept_id, "Dr. Sara Ahmed", "Software Design", 24)
    manager.add_teacher(uni_id, se_dept_id, "Mr. Hassan Khan", "Testing", 22)
    manager.add_teacher(uni_id, se_dept_id, "Dr. Zainab Ali", "DevOps", 20)
    
    # SE Rooms
    manager.add_room(uni_id, se_dept_id, "SE101", "Lecture Hall 1", 55, "Lecture")
    manager.add_room(uni_id, se_dept_id, "SE102", "Lecture Hall 2", 50, "Lecture")
    manager.add_room(uni_id, se_dept_id, "SE201", "Lab 1", 28, "Lab")
    manager.add_room(uni_id, se_dept_id, "SE202", "Lab 2", 28, "Lab")
    
    # SE Subjects
    se_teachers = manager.list_teachers(uni_id, se_dept_id)
    
    manager.add_subject(uni_id, se_dept_id, "SE101", "Software Engineering Principles", "Lecture", 3, se_teachers[0]['id'])
    manager.add_subject(uni_id, se_dept_id, "SE102", "Software Testing", "Lecture", 3, se_teachers[1]['id'])
    manager.add_subject(uni_id, se_dept_id, "SE103", "DevOps and Cloud", "Lecture", 3, se_teachers[2]['id'])
    manager.add_subject(uni_id, se_dept_id, "SE201", "Design Lab", "Lab", 2, se_teachers[0]['id'])
    manager.add_subject(uni_id, se_dept_id, "SE202", "Testing Lab", "Lab", 2, se_teachers[1]['id'])
    
    # =====================================================================
    # ARTIFICIAL INTELLIGENCE DEPARTMENT
    # =====================================================================
    
    print("[*] Setting up Artificial Intelligence Department...")
    ai_dept_id = manager.add_department(uni_id, "AI", "Artificial Intelligence", "AI Building")
    
    # AI Sections
    manager.add_section(uni_id, ai_dept_id, "AI-1A", 25)
    manager.add_section(uni_id, ai_dept_id, "AI-1B", 27)
    manager.add_section(uni_id, ai_dept_id, "AI-2A", 26)
    
    # AI Teachers
    manager.add_teacher(uni_id, ai_dept_id, "Dr. Imran Khan", "Machine Learning", 24)
    manager.add_teacher(uni_id, ai_dept_id, "Dr. Ayesha Siddiqui", "Deep Learning", 22)
    manager.add_teacher(uni_id, ai_dept_id, "Mr. Bilal Ahmed", "NLP", 20)
    
    # AI Rooms
    manager.add_room(uni_id, ai_dept_id, "AI101", "Lecture Hall 1", 40, "Lecture")
    manager.add_room(uni_id, ai_dept_id, "AI102", "Lecture Hall 2", 40, "Lecture")
    manager.add_room(uni_id, ai_dept_id, "AI201", "GPU Lab", 25, "Lab")
    manager.add_room(uni_id, ai_dept_id, "AI202", "Research Lab", 20, "Lab")
    
    # AI Subjects
    ai_teachers = manager.list_teachers(uni_id, ai_dept_id)
    
    manager.add_subject(uni_id, ai_dept_id, "AI101", "Introduction to AI", "Lecture", 3, ai_teachers[0]['id'])
    manager.add_subject(uni_id, ai_dept_id, "AI102", "Machine Learning", "Lecture", 3, ai_teachers[0]['id'])
    manager.add_subject(uni_id, ai_dept_id, "AI103", "Deep Learning", "Lecture", 3, ai_teachers[1]['id'])
    manager.add_subject(uni_id, ai_dept_id, "AI201", "ML Lab", "Lab", 2, ai_teachers[0]['id'])
    manager.add_subject(uni_id, ai_dept_id, "AI202", "DL Lab", "Lab", 2, ai_teachers[1]['id'])
    
    print("\n[✓] Demo university setup complete!")
    
    # Display summary
    print("\n" + "="*70)
    print("DEMO UNIVERSITY SUMMARY")
    print("="*70)
    
    summary = manager.get_university_summary(uni_id)
    print(f"\nUniversity: {summary['university_name']}")
    print(f"City: {summary['city']}")
    print(f"Departments: {summary['departments']}")
    print(f"Sections: {summary['sections']}")
    print(f"Teachers: {summary['teachers']}")
    print(f"Rooms: {summary['rooms']}")
    print(f"Subjects: {summary['subjects']}")
    
    print("\n[*] University ID: " + uni_id)
    print("[*] Data saved to: universities.json")
    
    return uni_id


def run_demo_scheduling(uni_id: str):
    """Run a demo scheduling session"""
    
    print("\n" + "="*70)
    print("RUNNING DEMO SCHEDULING")
    print("="*70)
    
    # Setup scheduler
    print("\n[*] Initializing scheduler for this university...")
    
    result = scheduler.generate_csp_backtracking_schedule(uni_id, verbose=True)
    
    if result['success']:
        print(f"\n[✓] Scheduling completed!")
        print(f"    Scheduled: {result['scheduled']} classes")
        print(f"    Failed: {result['failed']} classes")
        print(f"    Completion: {result['completion_rate']:.2f}%")
        print(f"    Time: {result['duration']:.2f} seconds")
        
        # Display sample timetable
        print("\n[*] Displaying sample timetable...")
        scheduler.display_timetable_by_section(uni_id, "CS-1A")
        
        # Display statistics
        scheduler.display_summary_statistics(uni_id)


if __name__ == "__main__":
    print("\n" + "="*70)
    print("AI TIMETABLE SCHEDULER - DEMO MODE")
    print("="*70)
    
    # Setup demo
    uni_id = setup_demo_university()
    
    # Run scheduling demo
    run_demo_scheduling(uni_id)
    
    print("\n[✓] Demo completed!")
    print("[*] Run 'python main_v2.py' to use the interactive menu system")
