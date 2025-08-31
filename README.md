# Event Registration System

A simple web application for event registration built with Python Flask, HTML/CSS, and MySQL. This system allows event organizers to create and manage events, while users can browse and register for events.

## Features

### For Normal Users:
- Browse all available events
- View detailed event information (name, image, location, price, description)
- Register for events by providing personal information (name, email, phone)

### For Event Organizers (Admins):
- Register as an event organizer
- Login to admin dashboard
- Create new events with details
- Edit existing events
- Delete events
- View all events in a table format

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS (with responsive design)
- **Database**: MySQL
- **Database Connector**: mysql-connector-python

## Project Structure

```
Event registration/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Landing page
│   ├── event_detail.html # Event details page
│   ├── register_event.html # Event registration form
│   ├── admin_register.html # Admin registration
│   ├── admin_login.html  # Admin login
│   ├── admin_dashboard.html # Admin dashboard
│   ├── add_event.html    # Add event form
│   └── edit_event.html   # Edit event form
└── static/
    └── style.css         # CSS styles
```

## Setup Instructions

### Prerequisites

1. **Python 3.7+** installed on your system
2. **XAMPP** installed and running (for MySQL database)
3. **Git** (optional, for cloning the repository)

### Step 1: Database Setup

1. **Start XAMPP**:
   - Open XAMPP Control Panel
   - Start Apache and MySQL services
   - Make sure both services are running (green status)

2. **Create Database**:
   - Open your web browser
   - Go to `http://localhost/phpmyadmin`
   - Click on "New" in the left sidebar
   - Enter database name: `event_registration`
   - Click "Create"

3. **Database Tables**:
   - The application will automatically create the required tables when you first run it
   - Tables created:
     - `admins` (id, org_name, email, password, created_at)
     - `events` (id, name, image_url, location, price, description, created_at)
     - `registrations` (id, event_id, full_name, email, phone, created_at)

### Step 2: Python Environment Setup

1. **Navigate to project directory**:
   ```bash
   cd "Event registration"
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Run the Application

1. **Start the Flask application**:
   ```bash
   python app.py
   ```

2. **Access the application**:
   - Open your web browser
   - Go to `http://localhost:5000`
   - You should see the event registration system homepage

## Usage Guide

### For Event Organizers:

1. **Register as Organizer**:
   - Click "Register as Organizer" in the navigation
   - Fill in organization name, email, and password
   - Click "Register"

2. **Login**:
   - Click "Admin Login" in the navigation
   - Enter your email and password
   - Click "Login"

3. **Manage Events**:
   - After login, you'll see the admin dashboard
   - Click "Add New Event" to create events
   - Use the table to view, edit, or delete existing events

### For Event Participants:

1. **Browse Events**:
   - Visit the homepage to see all available events
   - Click "View Details" to see more information about an event

2. **Register for Events**:
   - Click "Register Now" on any event
   - Fill in your name, email, and phone number
   - Click "Complete Registration"

## Database Configuration

The application is configured to connect to MySQL with these default settings:
- Host: localhost
- User: root
- Password: (empty - default XAMPP setting)
- Database: event_registration

If you need to change these settings, edit the `DB_CONFIG` dictionary in `app.py`.

## Security Notes

⚠️ **Important**: This is a simple demo application with basic security. For production use:

1. **Password Security**: Passwords are stored in plain text. Use password hashing (e.g., bcrypt) in production.
2. **Session Security**: Change the secret key in `app.py` to a secure random string.
3. **Input Validation**: Add more robust input validation and sanitization.
4. **SQL Injection**: While using parameterized queries, consider additional security measures.
5. **HTTPS**: Use HTTPS in production environments.

## Troubleshooting

### Common Issues:

1. **Database Connection Error**:
   - Make sure XAMPP MySQL service is running
   - Check if the database `event_registration` exists
   - Verify database credentials in `app.py`

2. **Port Already in Use**:
   - Change the port in `app.py` (line: `app.run(debug=True, host='0.0.0.0', port=5000)`)
   - Or stop other applications using port 5000

3. **Module Not Found Errors**:
   - Make sure you've installed requirements: `pip install -r requirements.txt`
   - Check if you're in the correct Python environment

4. **Template Errors**:
   - Ensure all template files are in the `templates/` folder
   - Check for proper Jinja2 syntax in HTML files

### Getting Help:

If you encounter issues:
1. Check the console output for error messages
2. Verify all prerequisites are installed
3. Ensure XAMPP services are running
4. Check file permissions and paths

## Contributing

This is a simple educational project. Feel free to:
- Add new features
- Improve the UI/UX
- Add better security measures
- Fix bugs
- Add more validation

## License

This project is open source and available under the MIT License.

## Contact

For questions or support, please refer to the troubleshooting section above or create an issue in the project repository.
