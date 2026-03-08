from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime

app = Flask(__name__)
CORS(app)  # allow cross-origin requests (for local development)


def local_answer(q: str) -> str:
    ql = q.lower()
    
    # Emergency and safety queries
    if 'emergency' in ql or 'urgent' in ql or 'help' in ql:
        return 'For emergencies: Call 911 immediately. Campus Security: Building G (555-0123). Emergency phones throughout campus. Medical emergency: Building C Health Center (555-0456).'
    if 'safety' in ql or 'secure' in ql or 'crime' in ql:
        return 'Campus Safety: 24/7 security patrols, emergency phones, well-lit pathways. Report incidents to security@campus.edu or call 555-0123. Safety app available.'
    if 'weather' in ql or 'rain' in ql or 'snow' in ql or 'forecast' in ql:
        return 'Current campus weather: Check weather.campus.edu for real-time updates. Indoor facilities available during inclement weather. Shuttle service continues in all conditions.'
    
    # Campus services and facilities
    if 'lost' in ql and 'found' in ql:
        return 'Lost and Found: Located in Building B Student Center. Hours: 08:00-20:00 weekdays. Call 555-0789 for inquiries.'
    if 'mail' in ql or 'package' in ql or 'post' in ql:
        return 'Campus Mail Services: Building H, Room 101. Student mailboxes available. Package pickup: Mon-Fri 09:00-17:00.'
    if 'printing' in ql or 'printer' in ql or 'copy' in ql:
        return 'Print Services: Library (Building A) and Computer Labs (Buildings J, K, L). Student ID required. Color printing available.'
    if 'bookstore' in ql or 'store' in ql or 'supplies' in ql:
        return 'Campus Bookstore: Building B, first floor. Textbooks, supplies, and campus merchandise. Hours: 08:00-18:00 weekdays.'
    if 'counseling' in ql or 'mental' in ql or 'support' in ql:
        return 'Counseling Services: Building C, third floor. Confidential support available. Call 555-0321 or visit counseling.campus.edu.'
    if 'career' in ql or 'job' in ql or 'internship' in ql:
        return 'Career Services: Building I, second floor. Resume help, job postings, internship opportunities. Appointments available.'
    
    # Academic support
    if 'tutor' in ql or 'tutoring' in ql or 'help' in ql and 'study' in ql:
        return 'Academic Tutoring: Available in Building A Library. Free peer tutoring for most subjects. Schedule at tutoring.campus.edu.'
    if 'disability' in ql or 'accessibility' in ql or 'accommodation' in ql:
        return 'Disability Services: Building C, Room 205. Support for students with disabilities. Contact accessibility@campus.edu.'
    if 'writing' in ql or 'center' in ql:
        return 'Writing Center: Building K, Room 101. Free writing assistance and workshops. Walk-ins welcome.'
    
    # Technology and IT
    if 'computer' in ql or 'lab' in ql:
        return 'Computer Labs: Open 24/7 in Buildings J (Science), K (Arts), L (Business). Equipment: PCs, Macs, printers, scanners.'
    if 'password' in ql or 'reset' in ql or 'login' in ql:
        return 'Password Reset: Visit helpdesk.campus.edu or Building J IT Services. Student ID required. 24/7 online support available.'
    if 'software' in ql or 'microsoft' in ql or 'office' in ql:
        return 'Software: Microsoft Office available on all campus computers. Free download for students at software.campus.edu.'
    
    # Transportation and parking
    if 'bike' in ql or 'bicycle' in ql:
        return 'Bike Services: Bike racks throughout campus. Bike repair station near Building D. Bike registration at Security Office.'
    if 'taxi' in ql or 'uber' in ql or 'lyft' in ql or 'rideshare' in ql:
        return 'Rideshare Pickup: Designated areas at Lot A main entrance. Taxi stand available 24/7. App-based services welcome.'
    
    # Campus life and activities
    if 'club' in ql or 'organization' in ql or 'student' in ql and 'group' in ql:
        return 'Student Organizations: Over 50 clubs available. Find your interest at clubs.campus.edu. Student Center (Building B) hosts meetings.'
    if 'volunteer' in ql or 'community' in ql or 'service' in ql:
        return 'Volunteer Opportunities: Community Service Office in Building B. Local partnerships and service projects available.'
    if 'rec' in ql or 'recreation' in ql or 'activity' in ql:
        return 'Recreational Activities: Intramural sports, fitness classes, outdoor adventures. Sign up at recreation.campus.edu.'
    
    # Dining and food services
    if 'vegan' in ql or 'vegetarian' in ql or 'dietary' in ql:
        return 'Special Diet Options: Available at all dining halls. Vegan, vegetarian, gluten-free, and allergen-free meals. Nutrition info online.'
    if 'coffee' in ql or 'cafe' in ql or 'starbucks' in ql:
        return 'Campus Coffee Shops: Building B Student Center, Building J Atrium. Specialty drinks, pastries, study spaces.'
    
    # Location-based queries (check these first)
    if 'where' in ql and ('library' in ql or 'book' in ql):
        return 'The main library is located in Building A, on the north side of campus. GPS: 40.7128° N, 74.0060° W. Walking distance from most dorms: 5-10 minutes.'
    if 'where' in ql and ('cafeteria' in ql or 'food' in ql or 'dining' in ql):
        return 'The main cafeteria is in Building B, central campus. GPS: 40.7129° N, 74.0061° W. Multiple dining halls available across campus. Quick walk from all academic buildings.'
    if 'where' in ql and ('gym' in ql or 'fitness' in ql or 'sports' in ql):
        return 'The fitness center is in Building D, east wing. GPS: 40.7130° N, 74.0062° W. Sports complex is adjacent in Building E. Outdoor tracks and fields nearby.'
    if 'where' in ql and ('health' in ql or 'medical' in ql or 'clinic' in ql):
        return 'Student Health Center is in Building C, second floor. GPS: 40.7131° N, 74.0063° W. Emergency: Building F, ground floor. Pharmacy on-site.'
    if 'where' in ql and ('parking' in ql or 'car' in ql):
        return 'Main parking lots: Lot A (visitor), Lot B (student), Lot C (faculty). Security office in Building G. Electric vehicle charging available.'
    if 'where' in ql and ('admission' in ql or 'apply' in ql):
        return 'Admissions office is in Building H, first floor. Walk-ins welcome Mon-Fri 9AM-5PM. Virtual tours available online.'
    if 'where' in ql and ('housing' in ql or 'dorm' in ql or 'residence' in ql):
        return 'Residential halls: North Complex (freshmen), South Complex (upperclassmen), West Towers (graduates). Central location near dining and recreation.'
    if 'where' in ql and ('wifi' in ql or 'internet' in ql):
        return 'WiFi access points throughout campus. Strongest signal in main buildings A-H. Outdoor coverage in quad areas.'
    if 'where' in ql and ('bus' in ql or 'shuttle' in ql):
        return 'Shuttle stops: Main entrance (Lot A), Library (Building A), Student Center (Building B). Real-time tracking app available.'
    if 'where' in ql and ('financial' in ql or 'aid' in ql or 'tuition' in ql):
        return 'Financial Aid office in Building I, third floor. Appointments recommended. Online portal for quick questions.'
    if 'where' in ql and ('class' in ql or 'course' in ql or 'lecture' in ql):
        return 'Academic buildings: Science (Building J), Arts (Building K), Business (Building L). Most classes within 5-minute walk of each other.'
    if 'where' in ql and ('event' in ql or 'calendar' in ql):
        return 'Events are held in the Student Center (Building B) auditorium or campus quad. Outdoor amphitheater for larger events.'
    if 'where' in ql and ('security' in ql or 'police' in ql):
        return 'Campus Security office in Building G, 24/7 operations. Emergency: dial 911. Security escorts available upon request.'
    
    # Building-specific locations
    if 'building a' in ql or 'building a' in ql:
        return 'Building A: Main Library and Academic Resources. Located north campus center. Features: 24/7 study spaces, research databases, group study rooms.'
    if 'building b' in ql:
        return 'Building B: Student Center with cafeteria, lounge, and event spaces. Central campus. Features: Student government offices, bookstore, ATM.'
    if 'building c' in ql:
        return 'Building C: Health Services and Counseling Center. East side of campus. Features: Medical care, mental health services, pharmacy.'
    if 'building d' in ql:
        return 'Building D: Fitness Center and Recreation Facilities. East campus. Features: Free weights, cardio equipment, fitness classes, locker rooms.'
    if 'building e' in ql:
        return 'Building E: Sports Complex and Athletic Facilities. Adjacent to Building D. Features: Basketball courts, volleyball, indoor track.'
    if 'building f' in ql:
        return 'Building F: Emergency Services and Campus Police. South campus. Features: 24/7 emergency response, first aid station.'
    if 'building g' in ql:
        return 'Building G: Security Office and Parking Administration. Near Lot A. Features: Parking permits, lost and found, security services.'
    if 'building h' in ql:
        return 'Building H: Admissions and Student Services. Main entrance area. Features: Admissions office, mail services, student ID center.'
    if 'building i' in ql:
        return 'Building I: Financial Aid and Business Office. Third floor. Features: Financial aid counseling, payment services, career services.'
    if 'building j' in ql:
        return 'Building J: Science and Technology Building. Northwest campus. Features: Computer labs, science labs, IT help desk.'
    if 'building k' in ql:
        return 'Building K: Arts and Humanities Building. Southwest campus. Features: Art studios, music rooms, writing center, theater.'
    if 'building l' in ql:
        return 'Building L: Business and Economics Building. Southeast campus. Features: Lecture halls, study spaces, business labs.'
    
    # General location queries
    if 'location' in ql or 'map' in ql or 'directions' in ql:
        return 'Campus map available at campus.edu/map. Use the mobile app for GPS navigation. Main entrance at Lot A. Walking paths marked throughout campus.'
    if 'nearest' in ql or 'closest' in ql:
        return 'For nearest facilities, check the campus map app or ask at the information desk in Building B. Most services within 5-10 minute walk.'
    
    # Original responses with enhanced location info
    if 'library' in ql:
        return 'Library hours: 9:00–20:00 weekdays, 10:00–18:00 weekends. Location: Building A. Features: 24/7 study spaces, research help, printing services.'
    if 'bus' in ql or 'shuttle' in ql:
        return 'Campus shuttle runs every 15 minutes Mon–Fri from 07:00–21:00. Stops at main buildings. Real-time tracking available on campus app.'
    if 'cafeteria' in ql or 'food' in ql or 'dining' in ql:
        return 'Main cafeteria open 08:00–19:00 on weekdays. Multiple dining options available in Building B. Special diet accommodations available.'
    if 'admission' in ql or 'apply' in ql or 'enrollment' in ql:
        return 'Visit the admissions page at admissions.campus.edu or email admissions@campus.edu. Office in Building H. Virtual campus tours available.'
    if 'parking' in ql:
        return 'Parking permits available at the security office in Building G. Visitor parking in Lot A. Electric vehicle charging stations available.'
    if 'wifi' in ql or 'internet' in ql:
        return 'Campus WiFi is available everywhere. Use your student ID as username. Access points in all buildings. Guest access available.'
    if 'gym' in ql or 'fitness' in ql or 'sports' in ql:
        return 'Fitness center open 06:00–22:00 daily in Building D. Various sports facilities in Building E. Personal training and classes available.'
    if 'health' in ql or 'medical' in ql or 'clinic' in ql:
        return 'Student Health Center located in Building C, open 08:00–17:00 weekdays. Walk-in and appointment services. Pharmacy on-site.'
    if 'events' in ql or 'calendar' in ql:
        return 'Check the campus events calendar at events.campus.edu for upcoming activities. Main venue: Building B. Student organizations host regular events.'
    if 'courses' in ql or 'classes' in ql or 'registration' in ql:
        return 'Course registration through the student portal. Contact academic advisor for help. Classes in Buildings J-L. Tutoring available in Building A.'
    if 'financial aid' in ql or 'tuition' in ql or 'fees' in ql:
        return 'Financial aid information at finaid.campus.edu. Scholarships and loans available. Office in Building I. Emergency aid programs available.'
    if 'housing' in ql or 'dorm' in ql or 'residence' in ql:
        return 'On-campus housing applications at housing.campus.edu. Various options available in residential complexes. All dorms include WiFi and laundry.'
    if 'hello' in ql or 'hi' in ql or 'greetings' in ql:
        return 'Hello! How can I help you with campus information today? Need directions, facility locations, or service information?'
    if 'bye' in ql or 'goodbye' in ql or 'thanks' in ql:
        return 'You\'re welcome! Have a great day on campus. Visit campus.edu/map for detailed directions and campus.edu/app for the mobile experience.'
    
    # General conversational responses
    if 'what time is it' in ql or 'current time' in ql:
        return f'Current server time is {datetime.datetime.now().strftime("%I:%M %p")}.'
    if 'what is the date' in ql or 'today' in ql or 'what day is it' in ql:
        return f'Today is {datetime.date.today().strftime("%A, %B %d, %Y")}.'
    if 'how are you' in ql or 'how do you do' in ql:
        return 'I\'m doing well, thank you! As your campus assistant, I\'m here to help with any campus-related questions.'
    
    # Fallback for unrecognized queries
    return f"For your question '{q}', as a campus assistant, I specialize in campus information. I can help with locations, services, facilities, and campus life. If this is a general question, you might find answers online. For campus help, try asking about library hours, parking, dining, health services, or 'where is [location]' for directions. Contact the information desk in Building B for additional assistance." 


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'status': 'Campus Assistant API Running',
        'usage': 'POST /ask with {"query": "your question"}',
        'example': 'curl -X POST http://localhost:5000/ask -H "Content-Type: application/json" -d \'{"query": "library hours"}\''
    })


@app.route('/ask', methods=['GET', 'POST'])
def ask():
    if request.method == 'GET':
        return jsonify({
            'status': 'Campus Assistant API',
            'message': 'Use POST method to ask questions',
            'usage': 'POST /ask with {"query": "your question"}',
            'example_queries': [
                'library hours',
                'where is the library',
                'building C',
                'emergency contacts',
                'WiFi setup'
            ]
        }), 200
    
    # Handle POST request
    data = request.get_json(silent=True) or {}
    q = data.get('query', '').strip()
    if not q:
        return jsonify({'answer': 'Please provide a query in your request.'}), 400
    
    answer = local_answer(q)
    return jsonify({'answer': answer})


if __name__ == '__main__':
    print('Starting backend on http://localhost:5000')
    app.run(host='0.0.0.0', port=5000)
