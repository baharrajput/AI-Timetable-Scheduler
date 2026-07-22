# =====================================================================
# FLASK WEB APPLICATION - Professional UI for Timetable Scheduler
# Modern, responsive web interface with Bootstrap 5
# =====================================================================

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, Response
from flask_cors import CORS
from datetime import datetime
import json
import os
import csv
import io
from university_manager import manager
from scheduler_v2 import scheduler
from constraint_engine import constraint_engine

# Initialize Flask app
app = Flask(__name__)
app.secret_key = "ai_timetable_scheduler_secret_key_2026"
CORS(app)

# Configuration
app.config['JSON_SORT_KEYS'] = False
app.config['TEMPLATES_AUTO_RELOAD'] = True

# =====================================================================
# UTILITY FUNCTIONS
# =====================================================================

def get_current_university():
    """Get currently selected university"""
    uni_id = session.get('current_university_id')
    if uni_id:
        return manager.get_university(uni_id)
    return None

def set_current_university(uni_id):
    """Set current university in session"""
    session['current_university_id'] = uni_id

# =====================================================================
# CSV IMPORT HELPERS
# =====================================================================

def _get_dept_by_code(uni_id, dept_code):
    """Find department by its code (case-insensitive)"""
    uni = manager.get_university(uni_id)
    if uni:
        for d in uni['departments']:
            if d['code'].upper() == str(dept_code).strip().upper():
                return d
    return None

def _get_teacher_by_name(dept, teacher_name):
    """Find teacher in a department by name (case-insensitive)"""
    target = teacher_name.strip().lower()
    for t in dept.get('teachers', []):
        if t['name'].strip().lower() == target:
            return t
    return None

# =====================================================================
# MAIN ROUTES
# =====================================================================

@app.route('/')
def index():
    """Main dashboard"""
    universities = manager.list_universities()
    
    # Get stats for dashboard
    total_universities = len(universities)
    total_depts = sum(len(uni['departments']) for uni in universities)
    total_teachers = sum(
        len(dept.get('teachers', [])) for uni in universities
        for dept in uni['departments']
    )

    # Compute per-university stats for the dashboard table
    universities_with_stats = []
    for uni in universities:
        depts = uni['departments']
        universities_with_stats.append({
            **uni,
            '_sections': sum(len(d.get('sections', [])) for d in depts),
            '_teachers': sum(len(d.get('teachers', [])) for d in depts),
            '_rooms': sum(len(d.get('rooms', [])) for d in depts),
        })

    return render_template('index.html',
                         universities=universities_with_stats,
                         total_universities=total_universities,
                         total_depts=total_depts,
                         total_teachers=total_teachers)

@app.route('/universities')
def list_universities():
    """List all universities with details"""
    universities = manager.list_universities()
    
    universities_with_stats = []
    for uni in universities:
        summary = manager.get_university_summary(uni['id'])
        universities_with_stats.append({
            'id': uni['id'],
            'name': uni['name'],
            'city': uni['city'],
            'established': uni.get('established', 'N/A'),
            'summary': summary
        })
    
    return render_template('universities.html', 
                         universities=universities_with_stats)

@app.route('/university/<uni_id>')
def view_university(uni_id):
    """View details of a university"""
    university = manager.get_university(uni_id)
    if not university:
        return redirect(url_for('list_universities'))
    
    set_current_university(uni_id)
    summary = manager.get_university_summary(uni_id)
    
    return render_template('university_detail.html',
                         university=university,
                         summary=summary)

@app.route('/create-university', methods=['GET', 'POST'])
def create_university():
    """Create new university"""
    if request.method == 'POST':
        data = request.get_json()
        
        name = data.get('name', '').strip()
        city = data.get('city', '').strip()
        
        if not name or not city:
            return jsonify({'success': False, 'error': 'Name and city required'}), 400
        
        uni_id = manager.create_university(name, city)
        set_current_university(uni_id)
        
        return jsonify({
            'success': True,
            'message': f'University "{name}" created successfully!',
            'uni_id': uni_id
        })
    
    return render_template('create_university.html')

@app.route('/api/departments/<uni_id>')
def get_departments(uni_id):
    """API: Get all departments in a university"""
    departments = manager.list_departments(uni_id)
    return jsonify(departments)

@app.route('/api/add-department', methods=['POST'])
def add_department():
    """API: Add department to university"""
    data = request.get_json()
    
    uni_id = data.get('uni_id')
    dept_code = data.get('dept_code', '').upper().strip()
    dept_name = data.get('dept_name', '').strip()
    building = data.get('building', '').strip()
    
    if not all([uni_id, dept_code, dept_name, building]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    dept_id = manager.add_department(uni_id, dept_code, dept_name, building)
    
    if dept_id:
        return jsonify({
            'success': True,
            'message': f'Department "{dept_code}" added successfully!',
            'dept_id': dept_id
        })
    
    return jsonify({'success': False, 'error': 'Failed to add department'}), 400

@app.route('/api/add-teacher', methods=['POST'])
def add_teacher():
    """API: Add teacher to department"""
    data = request.get_json()
    
    uni_id = data.get('uni_id')
    dept_id = data.get('dept_id')
    teacher_name = data.get('teacher_name', '').strip()
    specialization = data.get('specialization', '').strip()
    max_hours = data.get('max_hours', 20)
    
    try:
        max_hours = int(max_hours)
    except ValueError:
        return jsonify({'success': False, 'error': 'Max hours must be a number'}), 400
    
    if not all([uni_id, dept_id, teacher_name, specialization]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    success = manager.add_teacher(uni_id, dept_id, teacher_name, specialization, max_hours)
    
    if success:
        return jsonify({
            'success': True,
            'message': f'Teacher "{teacher_name}" added successfully!'
        })
    
    return jsonify({'success': False, 'error': 'Failed to add teacher'}), 400

@app.route('/api/add-room', methods=['POST'])
def add_room():
    """API: Add room to department"""
    data = request.get_json()
    
    uni_id = data.get('uni_id')
    dept_id = data.get('dept_id')
    room_code = data.get('room_code', '').upper().strip()
    room_name = data.get('room_name', '').strip()
    capacity = data.get('capacity', 30)
    room_type = data.get('room_type', 'Lecture')
    
    try:
        capacity = int(capacity)
    except ValueError:
        return jsonify({'success': False, 'error': 'Capacity must be a number'}), 400
    
    if not all([uni_id, dept_id, room_code, room_name]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    success = manager.add_room(uni_id, dept_id, room_code, room_name, capacity, room_type)
    
    if success:
        return jsonify({
            'success': True,
            'message': f'Room "{room_code}" added successfully!'
        })
    
    return jsonify({'success': False, 'error': 'Failed to add room'}), 400

@app.route('/api/add-section', methods=['POST'])
def add_section():
    """API: Add section to department"""
    data = request.get_json()
    
    uni_id = data.get('uni_id')
    dept_id = data.get('dept_id')
    section_code = data.get('section_code', '').upper().strip()
    student_count = data.get('student_count', 30)
    
    try:
        student_count = int(student_count)
    except ValueError:
        return jsonify({'success': False, 'error': 'Student count must be a number'}), 400
    
    if not all([uni_id, dept_id, section_code]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    success = manager.add_section(uni_id, dept_id, section_code, student_count)
    
    if success:
        return jsonify({
            'success': True,
            'message': f'Section "{section_code}" added successfully!'
        })
    
    return jsonify({'success': False, 'error': 'Failed to add section'}), 400

@app.route('/api/teachers/<uni_id>/<dept_id>')
def get_teachers(uni_id, dept_id):
    """API: Get all teachers in a department"""
    teachers = manager.list_teachers(uni_id, dept_id)
    return jsonify(teachers)

@app.route('/api/add-subject', methods=['POST'])
def add_subject():
    """API: Add subject to department"""
    data = request.get_json()
    
    uni_id = data.get('uni_id')
    dept_id = data.get('dept_id')
    subject_code = data.get('subject_code', '').upper().strip()
    subject_name = data.get('subject_name', '').strip()
    subject_type = data.get('subject_type', 'Lecture')
    credits = data.get('credits', 3)
    teacher_id = data.get('teacher_id')
    
    try:
        credits = int(credits)
    except ValueError:
        return jsonify({'success': False, 'error': 'Credits must be a number'}), 400
    
    if not all([uni_id, dept_id, subject_code, subject_name, teacher_id]):
        return jsonify({'success': False, 'error': 'All fields required'}), 400
    
    success = manager.add_subject(uni_id, dept_id, subject_code, subject_name,
                                 subject_type, credits, teacher_id)
    
    if success:
        return jsonify({
            'success': True,
            'message': f'Subject "{subject_code}" assigned successfully!'
        })
    
    return jsonify({'success': False, 'error': 'Failed to add subject'}), 400

# =====================================================================
# EDIT / DELETE ROUTES
# =====================================================================

@app.route('/api/update-department', methods=['POST'])
def update_department():
    d = request.get_json()
    ok = manager.update_department(d['uni_id'], d['dept_id'],
                                   d['dept_code'], d['dept_name'], d['building'])
    return jsonify({'success': ok, 'message': 'Department updated!' if ok else 'Update failed'})

@app.route('/api/delete-department', methods=['POST'])
def delete_department():
    d = request.get_json()
    ok = manager.delete_department(d['uni_id'], d['dept_id'])
    return jsonify({'success': ok, 'message': 'Department deleted!' if ok else 'Delete failed'})

@app.route('/api/update-teacher', methods=['POST'])
def update_teacher():
    d = request.get_json()
    try:
        max_h = int(d.get('max_hours', 20))
    except ValueError:
        max_h = 20
    ok = manager.update_teacher(d['uni_id'], d['dept_id'], d['teacher_id'],
                                d['teacher_name'], d['specialization'], max_h)
    return jsonify({'success': ok, 'message': 'Teacher updated!' if ok else 'Update failed'})

@app.route('/api/delete-teacher', methods=['POST'])
def delete_teacher():
    d = request.get_json()
    ok = manager.delete_teacher(d['uni_id'], d['dept_id'], d['teacher_id'])
    return jsonify({'success': ok, 'message': 'Teacher deleted!' if ok else 'Delete failed'})

@app.route('/api/update-room', methods=['POST'])
def update_room():
    d = request.get_json()
    try:
        cap = int(d.get('capacity', 30))
    except ValueError:
        cap = 30
    ok = manager.update_room(d['uni_id'], d['dept_id'], d['room_id'],
                             d['room_name'], cap, d['room_type'])
    return jsonify({'success': ok, 'message': 'Room updated!' if ok else 'Update failed'})

@app.route('/api/delete-room', methods=['POST'])
def delete_room():
    d = request.get_json()
    ok = manager.delete_room(d['uni_id'], d['dept_id'], d['room_id'])
    return jsonify({'success': ok, 'message': 'Room deleted!' if ok else 'Delete failed'})

@app.route('/api/update-section', methods=['POST'])
def update_section():
    d = request.get_json()
    try:
        cnt = int(d.get('student_count', 30))
    except ValueError:
        cnt = 30
    ok = manager.update_section(d['uni_id'], d['dept_id'],
                                d['old_code'], d['section_code'], cnt)
    return jsonify({'success': ok, 'message': 'Section updated!' if ok else 'Update failed'})

@app.route('/api/delete-section', methods=['POST'])
def delete_section():
    d = request.get_json()
    ok = manager.delete_section(d['uni_id'], d['dept_id'], d['section_code'])
    return jsonify({'success': ok, 'message': 'Section deleted!' if ok else 'Delete failed'})

@app.route('/api/update-subject', methods=['POST'])
def update_subject():
    d = request.get_json()
    try:
        creds = int(d.get('credits', 3))
    except ValueError:
        creds = 3
    ok = manager.update_subject(d['uni_id'], d['dept_id'], d['subject_code'],
                                d['subject_name'], d['subject_type'], creds, d['teacher_id'])
    return jsonify({'success': ok, 'message': 'Subject updated!' if ok else 'Update failed'})

@app.route('/api/delete-subject', methods=['POST'])
def delete_subject():
    d = request.get_json()
    ok = manager.delete_subject(d['uni_id'], d['dept_id'], d['subject_code'])
    return jsonify({'success': ok, 'message': 'Subject deleted!' if ok else 'Delete failed'})

@app.route('/api/delete-university', methods=['POST'])
def delete_university():
    d = request.get_json()
    ok = manager.delete_university(d['uni_id'])
    return jsonify({'success': ok, 'message': 'University deleted!' if ok else 'Delete failed'})

# =====================================================================
# SCHEDULING ROUTES
# =====================================================================

@app.route('/schedule')
def schedule_page():
    """Scheduling page"""
    universities = manager.list_universities()
    
    if not universities:
        return render_template('schedule.html',
                             universities=universities,
                             message="No universities found. Create one first!")
    
    return render_template('schedule.html', universities=universities)

@app.route('/api/generate-schedule', methods=['POST'])
def generate_schedule():
    """API: Generate timetable"""
    data = request.get_json()
    uni_id = data.get('uni_id')
    
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'success': False, 'error': 'University not found'}), 404
    
    try:
        result = scheduler.generate_csp_backtracking_schedule(uni_id, verbose=False)
        
        return jsonify({
            'success': True,
            'message': 'Timetable generated successfully!',
            'result': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error generating schedule: {str(e)}'
        }), 500

@app.route('/timetable/<uni_id>/<section_code>')
def view_timetable(uni_id, section_code):
    """View timetable for a section"""
    university = manager.get_university(uni_id)
    if not university:
        return redirect(url_for('list_universities'))

    saved_timetable = manager.get_timetable(uni_id)
    timetable_data = saved_timetable.get(section_code) if saved_timetable else None

    if not timetable_data:
        return render_template('timetable.html',
                             university=university,
                             section_code=section_code,
                             error="No timetable found. Generate schedule first!")

    return render_template('timetable.html',
                         university=university,
                         section_code=section_code,
                         timetable=timetable_data)

@app.route('/api/timetable/<uni_id>/<section_code>')
def get_timetable_api(uni_id, section_code):
    """API: Get timetable data"""
    saved_timetable = manager.get_timetable(uni_id)
    timetable_data = saved_timetable.get(section_code) if saved_timetable else None

    if not timetable_data:
        return jsonify({'error': 'No timetable found'}), 404

    return jsonify(timetable_data)

@app.route('/view-schedule/<uni_id>')
def view_schedule(uni_id):
    """View full schedule with filters"""
    university = manager.get_university(uni_id)
    if not university:
        return redirect(url_for('list_universities'))

    saved_timetable = manager.get_timetable(uni_id)
    stats = manager.get_scheduling_stats(uni_id)

    return render_template('view_schedule.html',
                         university=university,
                         has_schedule=bool(saved_timetable),
                         stats=stats or {})

@app.route('/api/schedule-data/<uni_id>')
def get_schedule_data(uni_id):
    """API: Get flat list of all scheduled classes for filtering"""
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'error': 'University not found'}), 404

    saved_timetable = manager.get_timetable(uni_id)
    if not saved_timetable:
        return jsonify({'classes': [], 'stats': {}})

    slot_name_map = {s['id']: s['name'] for s in university.get('time_slots', [])}

    # Build dept_id -> dept_code map
    dept_code_map = {d['id']: d['code'] for d in university['departments']}

    classes = []
    for section_code, days in saved_timetable.items():
        for day, slots in days.items():
            for slot_id, class_info in slots.items():
                if class_info:
                    dept_id = class_info.get('department', '')
                    classes.append({
                        'section': section_code,
                        'day': day,
                        'time': slot_name_map.get(slot_id, slot_id),
                        'slot_id': slot_id,
                        'subject_code': class_info.get('subject_code', ''),
                        'subject_name': class_info.get('subject_name', ''),
                        'teacher': class_info.get('teacher_name', ''),
                        'room': class_info.get('room_name', ''),
                        'type': class_info.get('type', ''),
                        'dept': dept_code_map.get(dept_id, dept_id),
                        'dept_id': dept_id,
                    })

    # Sort by day order then time
    day_order = {d: i for i, d in enumerate(university.get('days', []))}
    classes.sort(key=lambda c: (day_order.get(c['day'], 99), c['slot_id']))

    stats = manager.get_scheduling_stats(uni_id)
    return jsonify({'classes': classes, 'stats': stats or {}})

@app.route('/statistics/<uni_id>')
def statistics(uni_id):
    """View statistics for a university"""
    university = manager.get_university(uni_id)
    if not university:
        return redirect(url_for('list_universities'))

    stats = manager.get_scheduling_stats(uni_id) or {}

    return render_template('statistics.html',
                         university=university,
                         stats=stats)

# =====================================================================
# DOWNLOAD ROUTES
# =====================================================================

@app.route('/api/download-timetable/<uni_id>')
def download_timetable(uni_id):
    """Download full timetable as CSV (all sections, flat format)"""
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'error': 'University not found'}), 404

    saved_timetable = manager.get_timetable(uni_id)
    if not saved_timetable:
        return jsonify({'error': 'No timetable found. Generate first.'}), 404

    slot_name_map  = {s['id']: s['name'] for s in university.get('time_slots', [])}
    dept_code_map  = {d['id']: d['code'] for d in university['departments']}
    day_order      = {d: i for i, d in enumerate(university.get('days', []))}

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Day', 'Time', 'Section', 'Subject Code', 'Subject Name',
                     'Type', 'Teacher', 'Room', 'Department'])

    rows = []
    for section_code, days_data in saved_timetable.items():
        for day, slots in days_data.items():
            for slot_id, cls in slots.items():
                if cls:
                    rows.append([
                        day,
                        slot_name_map.get(slot_id, slot_id),
                        section_code,
                        cls.get('subject_code', ''),
                        cls.get('subject_name', ''),
                        cls.get('type', ''),
                        cls.get('teacher_name', ''),
                        cls.get('room_name', ''),
                        dept_code_map.get(cls.get('department', ''), ''),
                    ])

    rows.sort(key=lambda r: (day_order.get(r[0], 99), r[1], r[2]))
    for row in rows:
        writer.writerow(row)

    uni_name = university['name'].replace(' ', '_')
    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename=timetable_{uni_name}.csv'}
    )


@app.route('/api/download-section/<uni_id>/<section_code>')
def download_section_timetable(uni_id, section_code):
    """Download a single section's timetable as CSV (grid format)"""
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'error': 'University not found'}), 404

    saved = manager.get_timetable(uni_id)
    section_data = (saved or {}).get(section_code)
    if not section_data:
        return jsonify({'error': 'No timetable for this section. Generate first.'}), 404

    days       = university.get('days', [])
    time_slots = university.get('time_slots', [])

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Time Slot'] + days)

    for slot in time_slots:
        row = [slot['name']]
        for day in days:
            cls = section_data.get(day, {}).get(slot['id'])
            if cls:
                row.append(f"{cls['subject_code']} | {cls['teacher_name']} | {cls['room_name']}")
            else:
                row.append('FREE')
        writer.writerow(row)

    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename=timetable_{section_code}.csv'}
    )


@app.route('/api/free-slots/<uni_id>')
def get_free_slots(uni_id):
    """API: Return free teachers / sections / rooms for every day+slot"""
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'error': 'University not found'}), 404

    saved = manager.get_timetable(uni_id)
    if not saved:
        return jsonify({'error': 'No timetable found. Generate first.'}), 404

    days       = university.get('days', [])
    time_slots = university.get('time_slots', [])

    # Collect all entities
    all_teachers = {}   # teacher_id -> name
    all_sections = []
    all_rooms    = {}   # room_id -> name

    for dept in university['departments']:
        for t in dept.get('teachers', []):
            all_teachers[t['id']] = {'name': t['name'], 'dept': dept['code']}
        for s in dept.get('sections', []):
            all_sections.append({'code': s['code'], 'dept': dept['code'], 'students': s.get('student_count', 0)})
        for r in dept.get('rooms', []):
            all_rooms[r['id']] = {'name': r['name'], 'type': r.get('type', ''), 'capacity': r.get('capacity', 0), 'dept': dept['code']}

    all_section_codes = {s['code'] for s in all_sections}

    free_data = {}
    for day in days:
        free_data[day] = {}
        for slot in time_slots:
            busy_teachers = set()
            busy_sections = set()
            busy_rooms    = set()

            for sec_code, days_data in saved.items():
                cls = days_data.get(day, {}).get(slot['id'])
                if cls:
                    busy_sections.add(sec_code)
                    if cls.get('teacher_id'):
                        busy_teachers.add(cls['teacher_id'])
                    if cls.get('room_id'):
                        busy_rooms.add(cls['room_id'])

            free_data[day][slot['id']] = {
                'slot_name': slot['name'],
                'free_teachers': [
                    {'id': k, 'name': v['name'], 'dept': v['dept']}
                    for k, v in all_teachers.items() if k not in busy_teachers
                ],
                'free_sections': [
                    s for s in all_sections if s['code'] not in busy_sections
                ],
                'free_rooms': [
                    {'id': k, 'name': v['name'], 'type': v['type'],
                     'capacity': v['capacity'], 'dept': v['dept']}
                    for k, v in all_rooms.items() if k not in busy_rooms
                ],
                'busy_count':  len(busy_sections),
                'free_teacher_count': len(all_teachers) - len(busy_teachers),
                'free_section_count': len(all_section_codes) - len(busy_sections),
                'free_room_count':    len(all_rooms) - len(busy_rooms),
            }

    return jsonify({
        'days': days,
        'time_slots': time_slots,
        'free_data': free_data,
        'totals': {
            'teachers': len(all_teachers),
            'sections': len(all_sections),
            'rooms':    len(all_rooms),
        }
    })

@app.route('/free-slots/<uni_id>')
def free_slots_page(uni_id):
    """Free slots viewer page"""
    university = manager.get_university(uni_id)
    if not university:
        return redirect(url_for('list_universities'))
    saved = manager.get_timetable(uni_id)
    return render_template('free_slots.html',
                           university=university,
                           has_schedule=bool(saved))

# =====================================================================
# CSV IMPORT / TEMPLATE ROUTES
# =====================================================================

UNIVERSITY_CSV_TEMPLATE = """\
type,field1,field2,field3,field4,field5,field6
university,FAST University,Islamabad,,,,
department,CS,Computer Science,CS Building,,,
department,SE,Software Engineering,SE Building,,,
department,AI,Artificial Intelligence,AI Building,,,
teacher,CS,Dr. Ahmed Hassan,Data Structures,24,,
teacher,CS,Dr. Sara Khan,OOP,20,,
teacher,SE,Dr. Ali Raza,Software Engineering,24,,
teacher,AI,Dr. Zara Malik,Machine Learning,20,,
room,CS,CS101,CS Lab 1,30,Lab,
room,CS,LH1,CS Lecture Hall,60,Lecture,
room,SE,SE101,SE Lab 1,25,Lab,
room,SE,LH2,SE Lecture Hall,50,Lecture,
room,AI,AI101,AI Lab,30,Lab,
room,AI,LH3,AI Lecture Hall,50,Lecture,
section,CS,CS-1A,30,,,
section,CS,CS-1B,28,,,
section,SE,SE-1A,25,,,
section,SE,SE-1B,30,,,
section,AI,AI-1A,28,,,
subject,CS,CS301,Data Structures,Lecture,3,Dr. Ahmed Hassan
subject,CS,CS302,OOP Lab,Lab,1,Dr. Sara Khan
subject,SE,SE301,Software Engineering,Lecture,3,Dr. Ali Raza
subject,AI,AI301,Machine Learning,Lecture,3,Dr. Zara Malik
"""

@app.route('/api/csv-template/university')
def university_csv_template():
    """Download the all-in-one university CSV template"""
    return Response(
        UNIVERSITY_CSV_TEMPLATE,
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=university_template.csv'}
    )

@app.route('/api/import-university-csv', methods=['POST'])
def import_university_csv():
    """
    Create a brand-new university + all its data from one CSV file.
    CSV row format:  type , field1 , field2 , field3 , field4 , field5 , field6
      university  : name , city
      department  : dept_code , dept_name , building
      teacher     : dept_code , name , specialization , max_hours
      room        : dept_code , room_code , room_name , capacity , type(Lecture/Lab)
      section     : dept_code , section_code , student_count
      subject     : dept_code , subject_code , subject_name , type , credits , teacher_name
    """
    file = request.files.get('file')
    if not file:
        return jsonify({'error': 'No file uploaded'}), 400

    try:
        content = file.read().decode('utf-8-sig')
        reader  = csv.reader(io.StringIO(content))
        rows    = [r for r in reader if r and r[0].strip().lower() not in ('', 'type')]
    except Exception as e:
        return jsonify({'error': f'Cannot read CSV: {e}'}), 400

    def cell(row, idx, default=''):
        try:
            return row[idx].strip()
        except IndexError:
            return default

    uni_id   = None
    uni_name = ''
    report   = {'university': None, 'departments': 0, 'teachers': 0,
                 'rooms': 0, 'sections': 0, 'subjects': 0, 'errors': []}

    # --- Pass 1: university row (must come first) ---
    for row in rows:
        rtype = cell(row, 0).lower()
        if rtype == 'university':
            name = cell(row, 1)
            city = cell(row, 2)
            if not name or not city:
                return jsonify({'error': 'university row must have name and city'}), 400
            uni_id   = manager.create_university(name, city)
            uni_name = name
            report['university'] = name
            break

    if not uni_id:
        return jsonify({'error': 'No "university" row found in CSV'}), 400

    # --- Pass 2: departments ---
    for i, row in enumerate(rows, 2):
        if cell(row, 0).lower() != 'department': continue
        code, name, building = cell(row,1).upper(), cell(row,2), cell(row,3)
        if not all([code, name, building]):
            report['errors'].append(f'Row {i} (department): dept_code, dept_name, building required'); continue
        did = manager.add_department(uni_id, code, name, building)
        if did: report['departments'] += 1
        else:   report['errors'].append(f'Row {i}: could not add dept {code}')

    # --- Pass 3: teachers ---
    for i, row in enumerate(rows, 2):
        if cell(row, 0).lower() != 'teacher': continue
        dept_code = cell(row, 1)
        name      = cell(row, 2)
        spec      = cell(row, 3)
        try:    max_h = int(float(cell(row, 4) or 20))
        except: max_h = 20
        dept = _get_dept_by_code(uni_id, dept_code)
        if not dept:
            report['errors'].append(f'Row {i} (teacher): dept "{dept_code}" not found'); continue
        if not name:
            report['errors'].append(f'Row {i} (teacher): name required'); continue
        if manager.add_teacher(uni_id, dept['id'], name, spec, max_h):
            report['teachers'] += 1
        else:
            report['errors'].append(f'Row {i}: could not add teacher {name}')

    # --- Pass 4: rooms ---
    for i, row in enumerate(rows, 2):
        if cell(row, 0).lower() != 'room': continue
        dept_code = cell(row, 1)
        r_code    = cell(row, 2).upper()
        r_name    = cell(row, 3)
        try:    cap = int(float(cell(row, 4) or 30))
        except: cap = 30
        rtype = cell(row, 5) or 'Lecture'
        if rtype not in ('Lecture', 'Lab'): rtype = 'Lecture'
        dept = _get_dept_by_code(uni_id, dept_code)
        if not dept:
            report['errors'].append(f'Row {i} (room): dept "{dept_code}" not found'); continue
        if not r_code:
            report['errors'].append(f'Row {i} (room): room_code required'); continue
        if manager.add_room(uni_id, dept['id'], r_code, r_name or r_code, cap, rtype):
            report['rooms'] += 1
        else:
            report['errors'].append(f'Row {i}: could not add room {r_code}')

    # --- Pass 5: sections ---
    for i, row in enumerate(rows, 2):
        if cell(row, 0).lower() != 'section': continue
        dept_code = cell(row, 1)
        sec_code  = cell(row, 2).upper()
        try:    count = int(float(cell(row, 3) or 30))
        except: count = 30
        dept = _get_dept_by_code(uni_id, dept_code)
        if not dept:
            report['errors'].append(f'Row {i} (section): dept "{dept_code}" not found'); continue
        if not sec_code:
            report['errors'].append(f'Row {i} (section): section_code required'); continue
        if manager.add_section(uni_id, dept['id'], sec_code, count):
            report['sections'] += 1
        else:
            report['errors'].append(f'Row {i}: could not add section {sec_code}')

    # --- Pass 6: subjects ---
    for i, row in enumerate(rows, 2):
        if cell(row, 0).lower() != 'subject': continue
        dept_code    = cell(row, 1)
        sub_code     = cell(row, 2).upper()
        sub_name     = cell(row, 3)
        stype        = cell(row, 4) or 'Lecture'
        if stype not in ('Lecture', 'Lab'): stype = 'Lecture'
        try:    creds = int(float(cell(row, 5) or 3))
        except: creds = 3
        teacher_name = cell(row, 6)
        dept = _get_dept_by_code(uni_id, dept_code)
        if not dept:
            report['errors'].append(f'Row {i} (subject): dept "{dept_code}" not found'); continue
        teacher = _get_teacher_by_name(dept, teacher_name)
        if not teacher:
            report['errors'].append(f'Row {i} (subject): teacher "{teacher_name}" not found in {dept_code}'); continue
        if manager.add_subject(uni_id, dept['id'], sub_code, sub_name, stype, creds, teacher['id']):
            report['subjects'] += 1
        else:
            report['errors'].append(f'Row {i}: could not add subject {sub_code}')

    msg = (f'University "{uni_name}" created! '
           f'{report["departments"]} depts, {report["teachers"]} teachers, '
           f'{report["rooms"]} rooms, {report["sections"]} sections, '
           f'{report["subjects"]} subjects added.')

    return jsonify({
        'success': True,
        'uni_id': uni_id,
        'message': msg,
        'report': report,
    })

CSV_TEMPLATES = {
    'departments': (
        'dept_code,dept_name,building\n'
        'CS,Computer Science,CS Building\n'
        'SE,Software Engineering,SE Building\n'
        'AI,Artificial Intelligence,AI Building\n'
    ),
    'teachers': (
        'dept_code,name,specialization,max_hours\n'
        'CS,Dr. Ahmed Hassan,Data Structures,24\n'
        'CS,Dr. Sara Khan,Object Oriented Programming,20\n'
        'SE,Dr. Ali Raza,Software Engineering,24\n'
    ),
    'sections': (
        'dept_code,section_code,student_count\n'
        'CS,CS-1A,30\n'
        'CS,CS-1B,28\n'
        'SE,SE-1A,25\n'
        'SE,SE-1B,30\n'
    ),
    'rooms': (
        'dept_code,room_code,room_name,capacity,type\n'
        'CS,CS101,CS Lab 1,30,Lab\n'
        'CS,CS201,CS Lecture Hall 1,60,Lecture\n'
        'SE,SE101,SE Lab 1,25,Lab\n'
        'SE,SE201,SE Lecture Hall 1,50,Lecture\n'
    ),
    'subjects': (
        'dept_code,subject_code,subject_name,type,credits,teacher_name\n'
        'CS,CS301,Data Structures,Lecture,3,Dr. Ahmed Hassan\n'
        'CS,CS302,OOP Lab,Lab,1,Dr. Sara Khan\n'
        'SE,SE301,Software Engineering,Lecture,3,Dr. Ali Raza\n'
    ),
}

@app.route('/api/csv-template/<entity_type>')
def csv_template(entity_type):
    """Download a ready-to-fill CSV template"""
    content = CSV_TEMPLATES.get(entity_type)
    if not content:
        return jsonify({'error': 'Invalid entity type'}), 400
    return Response(
        content,
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename={entity_type}_template.csv'}
    )

@app.route('/api/import-csv/<uni_id>', methods=['POST'])
def import_csv(uni_id):
    """Import entities from an uploaded CSV file"""
    university = manager.get_university(uni_id)
    if not university:
        return jsonify({'error': 'University not found'}), 404

    entity_type = request.form.get('entity_type', '').strip()
    file = request.files.get('file')

    if not file or not entity_type:
        return jsonify({'error': 'File and entity type are required'}), 400

    try:
        content = file.read().decode('utf-8-sig')
        reader = csv.DictReader(io.StringIO(content))
        rows = [r for r in reader if any(v.strip() for v in r.values())]
    except Exception as e:
        return jsonify({'error': f'Cannot read CSV: {str(e)}'}), 400

    if not rows:
        return jsonify({'error': 'CSV file is empty or has no data rows'}), 400

    success, errors = 0, []

    if entity_type == 'departments':
        for i, row in enumerate(rows, 2):
            code     = row.get('dept_code', '').strip().upper()
            name     = row.get('dept_name', '').strip()
            building = row.get('building', '').strip()
            if not all([code, name, building]):
                errors.append(f'Row {i}: dept_code, dept_name, building all required'); continue
            try:
                did = manager.add_department(uni_id, code, name, building)
                if did: success += 1
                else: errors.append(f'Row {i}: Could not add "{code}"')
            except Exception as e:
                errors.append(f'Row {i}: {e}')

    elif entity_type == 'teachers':
        for i, row in enumerate(rows, 2):
            dept_code = row.get('dept_code', '').strip()
            name      = row.get('name', '').strip()
            spec      = row.get('specialization', '').strip()
            try:
                max_h = int(float(row.get('max_hours', 20) or 20))
            except ValueError:
                max_h = 20
            dept = _get_dept_by_code(uni_id, dept_code)
            if not dept:
                errors.append(f'Row {i}: Department "{dept_code}" not found — add departments first'); continue
            if not name:
                errors.append(f'Row {i}: name is required'); continue
            try:
                if manager.add_teacher(uni_id, dept['id'], name, spec, max_h): success += 1
                else: errors.append(f'Row {i}: Could not add teacher "{name}"')
            except Exception as e:
                errors.append(f'Row {i}: {e}')

    elif entity_type == 'sections':
        for i, row in enumerate(rows, 2):
            dept_code  = row.get('dept_code', '').strip()
            sec_code   = row.get('section_code', '').strip().upper()
            try:
                count = int(float(row.get('student_count', 30) or 30))
            except ValueError:
                count = 30
            dept = _get_dept_by_code(uni_id, dept_code)
            if not dept:
                errors.append(f'Row {i}: Department "{dept_code}" not found'); continue
            if not sec_code:
                errors.append(f'Row {i}: section_code required'); continue
            try:
                if manager.add_section(uni_id, dept['id'], sec_code, count): success += 1
                else: errors.append(f'Row {i}: Could not add section "{sec_code}"')
            except Exception as e:
                errors.append(f'Row {i}: {e}')

    elif entity_type == 'rooms':
        for i, row in enumerate(rows, 2):
            dept_code = row.get('dept_code', '').strip()
            r_code    = row.get('room_code', '').strip().upper()
            r_name    = row.get('room_name', '').strip()
            try:
                cap = int(float(row.get('capacity', 30) or 30))
            except ValueError:
                cap = 30
            rtype = row.get('type', 'Lecture').strip()
            if rtype not in ('Lecture', 'Lab'):
                rtype = 'Lecture'
            dept = _get_dept_by_code(uni_id, dept_code)
            if not dept:
                errors.append(f'Row {i}: Department "{dept_code}" not found'); continue
            if not r_code:
                errors.append(f'Row {i}: room_code required'); continue
            try:
                if manager.add_room(uni_id, dept['id'], r_code, r_name or r_code, cap, rtype): success += 1
                else: errors.append(f'Row {i}: Could not add room "{r_code}"')
            except Exception as e:
                errors.append(f'Row {i}: {e}')

    elif entity_type == 'subjects':
        for i, row in enumerate(rows, 2):
            dept_code    = row.get('dept_code', '').strip()
            sub_code     = row.get('subject_code', '').strip().upper()
            sub_name     = row.get('subject_name', '').strip()
            stype        = row.get('type', 'Lecture').strip()
            teacher_name = row.get('teacher_name', '').strip()
            try:
                creds = int(float(row.get('credits', 3) or 3))
            except ValueError:
                creds = 3
            if stype not in ('Lecture', 'Lab'):
                stype = 'Lecture'
            dept = _get_dept_by_code(uni_id, dept_code)
            if not dept:
                errors.append(f'Row {i}: Department "{dept_code}" not found'); continue
            teacher = _get_teacher_by_name(dept, teacher_name)
            if not teacher:
                errors.append(f'Row {i}: Teacher "{teacher_name}" not found in {dept_code} — add teachers first'); continue
            try:
                if manager.add_subject(uni_id, dept['id'], sub_code, sub_name, stype, creds, teacher['id']): success += 1
                else: errors.append(f'Row {i}: Could not add subject "{sub_code}"')
            except Exception as e:
                errors.append(f'Row {i}: {e}')

    else:
        return jsonify({'error': f'Unknown entity type: {entity_type}'}), 400

    return jsonify({
        'success_count': success,
        'error_count': len(errors),
        'errors': errors[:15],
        'message': f'Done! {success} added, {len(errors)} errors.'
    })

# =====================================================================
# ERROR HANDLERS
# =====================================================================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('error.html', 
                         error_code=404,
                         error_message="Page not found"), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('error.html',
                         error_code=500,
                         error_message="Internal server error"), 500

# =====================================================================
# MAIN
# =====================================================================

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🎓 AI TIMETABLE SCHEDULER - WEB INTERFACE")
    print("="*70)
    print("\n[*] Starting Flask server...")
    print("[*] Open browser and go to: http://localhost:5000")
    print("[*] Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
