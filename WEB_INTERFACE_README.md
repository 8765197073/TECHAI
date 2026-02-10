# AI Automation Dashboard

An attractive, interactive web interface for managing multiple AI skill sets and autonomous agents.

## Features

### 🎯 Multiple Skill Sets
- **Calculators** - Basic and expression-based mathematical operations
- **Validators** - Age validation and eligibility checking
- **AI Agents** - Code generation and task automation
- **NLP** - Text analysis and voice interfaces
- **Analytics** - Data analysis and trend detection

### 🤖 Autonomous Agents
Each skill set includes multiple specialized agents:
- Real-time execution monitoring
- Task history tracking
- Success rate monitoring
- Performance metrics

### 🎨 User Interface
- Modern, gradient-based design
- Smooth animations and transitions
- Responsive grid layout
- Interactive modals for agent details
- Live execution console
- Task history table
- Real-time statistics

### ⚡ Capabilities
- Execute tasks directly from the dashboard
- Monitor agent status and performance
- View complete task execution history
- Real-time console output
- Quick agent selection and execution
- Performance metrics display

## Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install flask==3.0.0
pip install flask-cors==4.0.0
pip install pyttsx3==2.90
```

### 2. Run the Application
```bash
python app.py
```

The dashboard will start on `http://localhost:5000`

## Project Structure
```
MANOJIT DAS/
├── app.py                  # Flask application backend
├── requirements.txt        # Python dependencies
├── templates/
│   └── dashboard.html      # Main HTML interface
└── static/
    ├── style.css           # Styling (1000+ lines)
    └── script.js           # Interactive features
```

## Usage

### 1. View Available Skills
Click on any skill card to view all agents in that category.

### 2. Explore Agents
Hover over agent cards to see details and features. Click to open the modal.

### 3. Execute Tasks
- **Quick Execution**: Select an agent and enter a task in the control panel
- **Direct Execution**: Click "Execute Agent" in the agent modal
- Press Enter or click the Execute button

### 4. Monitor Progress
- **Live Console**: Watch real-time execution messages
- **Task History**: View all completed tasks with timestamps
- **Statistics**: Monitor active agents and success rates

## API Endpoints

### GET /
Returns the main dashboard HTML

### GET /api/skills
Returns all available skills and agents
```json
{
    "calculators": {
        "name": "🧮 Calculators",
        "agents": [...]
    }
}
```

### GET /api/agent/<agent_id>
Get details about a specific agent

### POST /api/agent/<agent_id>
Execute an agent directly

### POST /api/execute
Execute a task
```json
{
    "type": "agent_id",
    "payload": {
        "task": "task description"
    }
}
```

### GET /api/history
Get task execution history

## Color Scheme

- **Primary**: Purple (`#6c5ce7`) - Main actions
- **Secondary**: Green (`#00b894`) - Success/Active status
- **Danger**: Red (`#ff7675`) - Errors
- **Warning**: Yellow (`#fdcb6e`) - Warnings
- **Background**: Light gray (`#f5f6fa`)

## Features in Detail

### Skill Cards
- Visual emoji icons
- Agent count badges
- Hover effects with elevation
- Click to view all related agents

### Agent Cards
- Status indicators (🟢 Live)
- Feature tags
- Smooth hover transitions
- Click to view full details

### Control Panel
- Agent selection dropdown
- Task input field
- Execute button with feedback
- Form validation

### Statistics Dashboard
- Active agents counter
- Tasks completed counter
- Average response time
- Success rate percentage

### History Table
- Task ID (searchable)
- Agent name
- Task description
- Result
- Timestamp
- Status badge

### Live Console
- Real-time output logging
- Color-coded messages
- Timestamp display
- Auto-scroll to latest
- Clear functionality

## Browser Compatibility

- Chrome/Chromium (Latest)
- Firefox (Latest)
- Safari (Latest)
- Edge (Latest)

## Customization

### Add New Skill
Edit `app.py` and add to `AI_SKILLS` dictionary:
```python
"new_skill": {
    "name": "📌 New Skill",
    "description": "Description",
    "agents": [
        {
            "id": "agent_id",
            "name": "Agent Name",
            "description": "Agent description",
            "features": ["Feature1", "Feature2"],
            "status": "active"
        }
    ]
}
```

### Modify Styling
Edit `static/style.css` to change:
- Colors (CSS variables at top)
- Fonts
- Spacing
- Animations

### Add New Endpoints
Add routes to `app.py`:
```python
@app.route('/api/new-endpoint')
def new_endpoint():
    return jsonify({'data': 'response'})
```

## Performance

- Load time: < 500ms
- Execution time: 0.2-0.5s per task
- Support for 10+ concurrent agents
- Responsive design (mobile to desktop)

## Security Notes

- No user authentication (development version)
- No sensitive data storage
- CORS disabled for production safety
- All inputs should be validated in production

## Troubleshooting

### Port Already in Use
Change port in `app.py`:
```python
app.run(debug=True, port=5001)  # Use different port
```

### Dependencies Error
Ensure all packages are installed:
```bash
pip install --upgrade -r requirements.txt
```

### Console Not Showing Output
Check browser console (F12) for errors

### Agents Not Loading
Verify `app.py` is running without errors

## Future Enhancements

- Database integration for persistent history
- User authentication and profiles
- Advanced scheduling
- Webhook integration
- Real-time WebSocket updates
- Export task history
- Custom agent creation UI
- Performance analytics

## License

Educational Use - Manojit Das Learning Project

## Support

For issues or questions, check the console output for error messages or contact the development team.

---

**Status**: ✅ All Systems Operational
**Updated**: February 2026
