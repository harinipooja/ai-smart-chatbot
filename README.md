# AI Smart Campus Assistant

A comprehensive, interactive web application that provides instant answers to campus-related questions with advanced features including location services, voice input, dark mode, and quick action buttons.

## ✨ Features

- **Interactive Chat Interface**: Modern, responsive design with conversation history and smooth animations
- **Advanced Location Services**: Detailed building locations, directions, walking times, and GPS coordinates
- **Voice Input Support**: Speech-to-text functionality for hands-free interaction (Chrome/Edge)
- **Dark Mode**: Toggle between light and dark themes with persistent preferences
- **Quick Action Buttons**: One-click access to common queries (Library, Food, Parking, WiFi, Gym, Shuttle)
- **Comprehensive Campus Information**: 50+ topics including emergency services, academic support, technology, transportation, and campus life
- **Fallback Support**: Works offline with local responses when backend is unavailable
- **Real-time Loading Indicators**: Visual feedback during query processing
- **Keyboard Support**: Press Enter to send messages
- **Mobile Responsive**: Optimized for all device sizes

## 🎯 Supported Topics

### Core Services
- **Academic**: Library hours, course registration, tutoring, writing center, disability services
- **Dining**: Cafeteria hours, special diets (vegan/vegetarian), coffee shops, nutrition info
- **Health & Safety**: Medical center, counseling, emergency contacts, campus security, safety tips
- **Technology**: WiFi access, computer labs, printing services, software downloads, password reset
- **Transportation**: Shuttle schedules, parking permits, bike services, rideshare pickup
- **Housing**: Dorm locations, applications, amenities, residential complexes

### Location Services
- **Buildings A-L**: Detailed descriptions, features, and amenities for all campus buildings
- **Parking Lots**: Lot A (visitor), Lot B (student), Lot C (faculty) with EV charging
- **Emergency Services**: Security office, health center, police station locations
- **Academic Buildings**: Science (J), Arts (K), Business (L) with specific features

### Campus Life
- **Recreation**: Fitness center, sports facilities, intramural activities, outdoor adventures
- **Student Services**: Career services, financial aid, admissions, mail services, lost & found
- **Organizations**: Student clubs, volunteer opportunities, community service
- **Events**: Calendar access, venues, student organization activities

## 🗺️ Campus Layout

The assistant includes detailed location information for campus buildings:

- **Building A**: Main Library and Academic Resources (North campus) - 24/7 study spaces, research databases
- **Building B**: Student Center with cafeteria, bookstore, ATM (Central campus)
- **Building C**: Health Services and Counseling Center (East campus) - Pharmacy on-site
- **Building D**: Fitness Center and Recreation Facilities (East campus) - Free weights, cardio, classes
- **Building E**: Sports Complex and Athletic Facilities (East campus) - Basketball, volleyball, indoor track
- **Building F**: Emergency Services and Campus Police (South campus) - 24/7 response
- **Building G**: Security Office and Parking Administration (Near Lot A) - Permits, lost & found
- **Building H**: Admissions and Student Services (Main entrance) - Mail services, ID center
- **Building I**: Financial Aid and Business Office (Third floor) - Career services, payments
- **Building J**: Science and Technology Building (Northwest campus) - Computer labs, IT help desk
- **Building K**: Arts and Humanities Building (Southwest campus) - Studios, writing center, theater
- **Building L**: Business and Economics Building (Southeast campus) - Lecture halls, business labs

**Parking Lots**: Lot A (visitor), Lot B (student), Lot C (faculty) with EV charging
**Residential Areas**: North Complex (freshmen), South Complex (upperclassmen), West Towers (graduates)

## 🚀 Quick Start

1. **Install Dependencies**:
   ```powershell
   python -m pip install -r requirements.txt
   ```

2. **Start Development Servers**:
   - **Windows Batch**: `start-dev.bat`
   - **PowerShell**: `.\start-dev.ps1`
   - **Manual**:
     ```powershell
     # Frontend (in one terminal)
     python -m http.server 3000
     # Backend (in another terminal)
     python backend.py
     ```

3. **Access the Application**:
   Open http://localhost:3000/index.html in your browser

4. **Try Sample Queries**:
   - "library hours" or click 📚 Library button
   - "where is the cafeteria" or click 🍽️ Food button
   - "parking information" or click 🚗 Parking button
   - "WiFi setup" or click 📶 WiFi button
   - "gym hours" or click 💪 Gym button
   - "bus schedule" or click 🚌 Shuttle button
   - "where is building C"
   - "emergency contacts"
   - "computer lab locations"
   - "career services"
   - "special diet options"

## 🎙️ Voice Input

Click the microphone button (🎤) to use voice input. Supported in:
- Google Chrome
- Microsoft Edge
- Other Chromium-based browsers

Voice input automatically fills the text field - just click Send when ready.

## 🌙 Dark Mode

Click the moon/sun icon in the top-right corner to toggle between light and dark themes. Your preference is automatically saved.

## 📱 Mobile Experience

The interface is fully responsive and optimized for:
- Smartphones and tablets
- Touch interactions
- Small screen layouts
- Voice input on mobile devices

## 🛠️ Development

- **Backend**: Flask with CORS support for local development
- **Frontend**: Vanilla JavaScript with modern CSS and ES6+ features
- **Voice Recognition**: Web Speech API (browser-dependent)
- **Storage**: localStorage for theme preferences
- **Testing**: Run `python test_backend.py` to verify backend functionality

## 📋 API Usage

The backend provides a simple REST API:

```powershell
# Test with PowerShell
Invoke-RestMethod -Uri 'http://localhost:5000/ask' -Method Post -Body (@{query='library hours'} | ConvertTo-Json) -ContentType 'application/json'
```

## 🔧 Customization

### Adding New Topics
Edit the `local_answer()` function in `backend.py` to add new query patterns and responses.

### Modifying Locations
Update building information in both `backend.py` and `index.html` localFallback function.

### Styling Changes
Modify the CSS in `index.html` for custom themes and layouts.

## 📞 Emergency Contacts

- **Campus Security**: Building G (555-0123) or 911
- **Health Center**: Building C (555-0456)
- **Counseling Services**: Building C (555-0321)
- **IT Help Desk**: Building J (555-0100)

## 📝 Notes

- The application includes both online and offline functionality
- All responses are pre-defined for demo purposes
- CORS is enabled for local development
- Voice input requires microphone permissions
- Dark mode preference persists across sessions
- The interface is fully responsive and works on mobile devices

---

**🎉 Ready to use!** Open `http://localhost:3000/index.html` in your browser and start exploring your enhanced campus assistant.
