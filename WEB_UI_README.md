# =====================================================================
# WEB INTERFACE - HOW TO RUN
# =====================================================================

## Installation

1. Install Flask and dependencies:
```bash
pip install -r requirements_web.txt
```

## Running the Web Server

1. Start the Flask application:
```bash
python app.py
```

2. Open your browser and go to:
```
http://localhost:5000
```

3. You should see the professional dashboard!

## Features

✨ **Dashboard** - Overview of all universities and statistics
🏛️ **Universities** - Create, view, and manage universities
👨‍🏫 **Departments** - Add departments per university
👨‍🎓 **Teachers** - Add teachers to departments
🏢 **Rooms** - Add lecture halls and laboratories
📚 **Subjects** - Create subjects and assign to teachers
⚙️ **Scheduling** - Generate timetables using CSP algorithm
📅 **Timetables** - View generated schedules
📊 **Statistics** - View scheduling metrics and performance

## UI Highlights

✅ Modern Bootstrap 5 design
✅ Responsive for mobile/tablet/desktop
✅ Professional color scheme
✅ Smooth animations and transitions
✅ Real-time form validation
✅ Toast notifications
✅ Loading indicators
✅ Tabbed interface for data management
✅ Interactive statistics with charts
✅ RESTful API endpoints

## Workflow

1. Create a university
   - Go to "New University"
   - Enter name and city
   
2. Add departments
   - Go to manage university
   - Click "Departments" tab
   - Fill form and click "Add"
   
3. Add teachers, rooms, sections, subjects
   - Use respective tabs
   - Select department
   - Fill required fields
   - Click "Add"
   
4. Generate timetable
   - Go to "Generate Schedule"
   - Select university
   - Click "Generate Timetable"
   - See results
   
5. View timetable
   - Navigate to university
   - Click "View Timetable"
   - See complete schedule

## API Endpoints

GET / - Dashboard
GET /universities - List all universities
GET /university/<uni_id> - View university details
GET /create-university - Create university page
POST /create-university - Create university (API)

GET /schedule - Scheduling page
POST /api/generate-schedule - Generate schedule

GET /api/departments/<uni_id> - Get departments
POST /api/add-department - Add department
POST /api/add-teacher - Add teacher
POST /api/add-room - Add room
POST /api/add-section - Add section
POST /api/add-subject - Add subject
GET /api/teachers/<uni_id>/<dept_id> - Get teachers
GET /api/timetable/<uni_id>/<section_code> - Get timetable

GET /timetable/<uni_id>/<section_code> - View timetable page
GET /statistics/<uni_id> - View statistics page

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5, Custom CSS
- **Charts**: Chart.js
- **Icons**: Font Awesome
- **Communication**: Fetch API / AJAX

## Browser Support

✅ Chrome (latest)
✅ Firefox (latest)
✅ Safari (latest)
✅ Edge (latest)
✅ Mobile browsers

## Tips

1. Data is persistent in universities.json
2. Create multiple universities to test multi-university support
3. Add more rooms = higher completion rate
4. Department isolation is strictly enforced
5. Use "Demo Setup" for sample data first

## Troubleshooting

Q: Port 5000 already in use?
A: Change port in app.py: `app.run(port=5001)`

Q: Templates not found?
A: Make sure you're running from the project directory

Q: Styles not loading?
A: Clear browser cache (Ctrl+Shift+R)

## Files Structure

```
app.py                     - Flask application
templates/
  ├── base.html           - Base template
  ├── index.html          - Dashboard
  ├── universities.html   - Universities list
  ├── create_university.html - Create form
  ├── university_detail.html  - Management panel
  ├── schedule.html       - Scheduling page
  ├── timetable.html      - Timetable view
  ├── statistics.html     - Statistics
  └── error.html          - Error pages
static/                    - CSS, JS, images
```

## Next Steps

1. Run the app: `python app.py`
2. Create a university
3. Add departments, teachers, rooms
4. Generate a schedule
5. View the timetable

**Enjoy the professional UI! 🎉**
