# =====================================================================
# AI TIMETABLE SCHEDULER - CONSOLE INTERFACE
# =====================================================================

from scheduler import (
    initialize_timetable, generate_random_timetable, timetable,
    display_timetable_by_section, display_timetable_by_teacher,
    display_timetable_by_room, display_summary_statistics,
    generate_csp_backtracking_timetable, compare_scheduling_algorithms, reset_timetable
)
from data import DEPARTMENTS, TEACHERS, LECTURE_ROOMS, LAB_ROOMS


def display_main_menu():
    print("\n" + "=" * 70)
    print("AI TIMETABLE SCHEDULER - MAIN MENU")
    print("=" * 70)
    print("\n1. Generate Random Timetable")
    print("2. Generate CSP Backtracking Timetable (With Heuristics)")
    print("3. Compare Algorithms (Random vs Backtracking)")
    print("4. Display Timetable by Section")
    print("5. Display Timetable by Teacher")
    print("6. Display Timetable by Room")
    print("7. Display Summary Statistics")
    print("8. Display All Sections Timetable")
    print("9. Exit")
    print("\n" + "=" * 70)


def list_all_sections():
    print("\n" + "=" * 70)
    print("AVAILABLE SECTIONS")
    print("=" * 70)
    for dept in DEPARTMENTS:
        print(f"\n{DEPARTMENTS[dept]['name']}:")
        for section in DEPARTMENTS[dept]['sections']:
            print(f"  - {section}")


def list_all_teachers():
    print("\n" + "=" * 70)
    print("AVAILABLE TEACHERS")
    print("=" * 70)
    for dept in TEACHERS:
        print(f"\nDepartment: {dept}")
        for t in TEACHERS[dept]:
            print(f"  {t['id']} - {t['name']} ({t['specialization']})")


def list_all_rooms():
    print("\n" + "=" * 70)
    print("AVAILABLE ROOMS")
    print("=" * 70)
    print("\nLecture Rooms:")
    for r in LECTURE_ROOMS:
        print(f"  {r['id']} - {r['name']} (Capacity: {r['capacity']})")
    print("\nLaboratory Rooms:")
    for r in LAB_ROOMS:
        print(f"  {r['id']} - {r['name']} (Capacity: {r['capacity']})")


def get_section_input():
    list_all_sections()
    sid = input("\nEnter section ID (e.g., CS-1A): ").strip().upper()
    for dept in DEPARTMENTS:
        if sid in DEPARTMENTS[dept]['sections']:
            return sid
    print("Invalid section ID!")
    return None


def get_teacher_input():
    list_all_teachers()
    tid = input("\nEnter teacher ID (e.g., T001): ").strip().upper()
    for dept in TEACHERS:
        for t in TEACHERS[dept]:
            if t['id'] == tid:
                return tid
    print("Invalid teacher ID!")
    return None


def get_room_input():
    list_all_rooms()
    rid = input("\nEnter room ID (e.g., LR101 or LAB01): ").strip().upper()
    for r in LECTURE_ROOMS + LAB_ROOMS:
        if r['id'] == rid:
            return rid
    print("Invalid room ID!")
    return None


def display_all_sections_timetable():
    for dept in DEPARTMENTS:
        for section in DEPARTMENTS[dept]['sections']:
            display_timetable_by_section(section)
            input("\nPress Enter to continue...")


def main():
    print("\n" + "*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + " " * 15 + "AI TIMETABLE SCHEDULER SYSTEM" + " " * 25 + "*")
    print("*" + " " * 20 + "Constraint Satisfaction Problem (CSP)" + " " * 11 + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print("\nTip: For the full Web UI run:  python app.py  then open http://localhost:5000\n")

    timetable_generated = False

    while True:
        display_main_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == '1':
            reset_timetable()
            initialize_timetable()
            scheduled, failed = generate_random_timetable()
            timetable_generated = True
            total = scheduled + failed
            rate = (scheduled / total * 100) if total else 0
            print(f"\nScheduled: {scheduled}  |  Failed: {failed}  |  Rate: {rate:.2f}%")

        elif choice == '2':
            reset_timetable()
            initialize_timetable()
            scheduled, failed, steps, conflicts = generate_csp_backtracking_timetable()
            timetable_generated = True
            total = scheduled + failed
            rate = (scheduled / total * 100) if total else 0
            print(f"\nScheduled: {scheduled}  |  Failed: {failed}  |  Rate: {rate:.2f}%")
            print(f"Backtrack steps: {steps}  |  Conflicts resolved: {conflicts}")

        elif choice == '3':
            compare_scheduling_algorithms()
            timetable_generated = True

        elif choice == '4':
            if not timetable_generated:
                print("\n⚠  Generate timetable first (option 1 or 2).")
            else:
                sid = get_section_input()
                if sid:
                    display_timetable_by_section(sid)

        elif choice == '5':
            if not timetable_generated:
                print("\n⚠  Generate timetable first (option 1 or 2).")
            else:
                tid = get_teacher_input()
                if tid:
                    display_timetable_by_teacher(tid)

        elif choice == '6':
            if not timetable_generated:
                print("\n⚠  Generate timetable first (option 1 or 2).")
            else:
                rid = get_room_input()
                if rid:
                    display_timetable_by_room(rid)

        elif choice == '7':
            if not timetable_generated:
                print("\n⚠  Generate timetable first (option 1 or 2).")
            else:
                display_summary_statistics()

        elif choice == '8':
            if not timetable_generated:
                print("\n⚠  Generate timetable first (option 1 or 2).")
            else:
                display_all_sections_timetable()

        elif choice == '9':
            print("\nGoodbye!")
            break

        else:
            print("\n⚠  Invalid choice. Enter 1–9.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting. Goodbye!")
