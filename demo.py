#!/usr/bin/env python
# Test script to demonstrate the backtracking scheduler

from scheduler import (
    initialize_timetable, 
    generate_random_timetable,
    generate_csp_backtracking_timetable,
    compare_scheduling_algorithms,
    display_summary_statistics,
    display_timetable_by_section,
    reset_timetable
)
from data import DEPARTMENTS

print("\n" + "=" * 80)
print(" " * 20 + "AI TIMETABLE SCHEDULER - DEMONSTRATION")
print("=" * 80)

# Demonstration
print("\n[1] Demonstrating Random Algorithm vs CSP Backtracking")
print("-" * 80)
compare_scheduling_algorithms()

print("\n[2] Using CSP Backtracking to generate new timetable")
print("-" * 80)
reset_timetable()
initialize_timetable()
scheduled, failed, backtrack, conflicts = generate_csp_backtracking_timetable()

print("\n[3] Displaying sample section timetable")
print("-" * 80)
display_summary_statistics()

# Display first section
sections = []
for dept in DEPARTMENTS:
    sections.extend(DEPARTMENTS[dept]['sections'][:1])

if sections:
    display_timetable_by_section(sections[0])

print("\n" + "=" * 80)
print("Demonstration Complete!")
print("=" * 80)
