from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# File upload configuration
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'event_registration'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

def init_database():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        
        # Create admins table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                id INT AUTO_INCREMENT PRIMARY KEY,
                org_name VARCHAR(255) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create events table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                image_url TEXT,
                location VARCHAR(255) NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create registrations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS registrations (
                id INT AUTO_INCREMENT PRIMARY KEY,
                event_id INT NOT NULL,
                full_name VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
            )
        """)
        
        connection.commit()
        cursor.close()
        connection.close()

init_database()

@app.route('/')
def index():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events ORDER BY created_at DESC")
        events = cursor.fetchall()
        cursor.close()
        connection.close()
        return render_template('index.html', events=events)
    return render_template('index.html', events=[])

@app.route('/event/<int:event_id>')
def event_detail(event_id):
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events WHERE id = %s", (event_id,))
        event = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if event:
            return render_template('event_detail.html', event=event)
    
    flash('Event not found!', 'error')
    return redirect(url_for('index'))

@app.route('/register_event/<int:event_id>', methods=['GET', 'POST'])
def register_event(event_id):
    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        phone = request.form['phone']
        
        if not all([full_name, email, phone]):
            flash('All fields are required!', 'error')
            return redirect(url_for('register_event', event_id=event_id))
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                    INSERT INTO registrations (event_id, full_name, email, phone)
                    VALUES (%s, %s, %s, %s)
                """, (event_id, full_name, email, phone))
                connection.commit()
                flash('Registration successful!', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('index'))
            except mysql.connector.Error as err:
                flash('Registration failed. Please try again.', 'error')
                cursor.close()
                connection.close()
    
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events WHERE id = %s", (event_id,))
        event = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if event:
            return render_template('register_event.html', event=event)
    
    flash('Event not found!', 'error')
    return redirect(url_for('index'))

@app.route('/admin/register', methods=['GET', 'POST'])
def admin_register():
    if request.method == 'POST':
        org_name = request.form['org_name']
        email = request.form['email']
        password = request.form['password']
        
        if not all([org_name, email, password]):
            flash('All fields are required!', 'error')
            return redirect(url_for('admin_register'))
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                    INSERT INTO admins (org_name, email, password)
                    VALUES (%s, %s, %s)
                """, (org_name, email, password))
                connection.commit()
                flash('Admin registration successful! Please login.', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('admin_login'))
            except mysql.connector.IntegrityError:
                flash('Email already exists!', 'error')
                cursor.close()
                connection.close()
    
    return render_template('admin_register.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM admins WHERE email = %s AND password = %s", (email, password))
            admin = cursor.fetchone()
            cursor.close()
            connection.close()
            
            if admin:
                session['admin_id'] = admin['id']
                session['admin_email'] = admin['email']
                session['admin_org'] = admin['org_name']
                flash('Login successful!', 'success')
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid email or password!', 'error')
    
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('admin_login'))
    
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        # Use a scalar subquery for count to avoid ONLY_FULL_GROUP_BY issues
        cursor.execute("""
            SELECT 
                e.*, 
                (SELECT COUNT(*) FROM registrations r WHERE r.event_id = e.id) AS registration_count
            FROM events e
            ORDER BY e.created_at DESC
        """)
        events = cursor.fetchall()
        cursor.close()
        connection.close()
        return render_template('admin_dashboard.html', events=events)
    
    return render_template('admin_dashboard.html', events=[])

@app.route('/admin/add_event', methods=['GET', 'POST'])
def add_event():
    if 'admin_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('admin_login'))
    
    if request.method == 'POST':
        name = request.form['name']
        location = request.form['location']
        price = request.form['price']
        description = request.form['description']
        
        if not all([name, location, price]):
            flash('Name, location, and price are required!', 'error')
            return redirect(url_for('add_event'))
        
        try:
            price = float(price)
        except ValueError:
            flash('Price must be a valid number!', 'error')
            return redirect(url_for('add_event'))
        
        # Handle file upload
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '':
                if allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    # Add timestamp to make filename unique
                    import time
                    timestamp = str(int(time.time()))
                    name_part, ext = filename.rsplit('.', 1)
                    filename = f"{name_part}_{timestamp}.{ext}"
                    
                    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(file_path)
                    image_url = f"uploads/{filename}"
                else:
                    flash('Invalid file type. Please upload PNG, JPG, JPEG, GIF, or WEBP files only.', 'error')
                    return redirect(url_for('add_event'))
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            try:
                cursor.execute("""
                    INSERT INTO events (name, image_url, location, price, description)
                    VALUES (%s, %s, %s, %s, %s)
                """, (name, image_url, location, price, description))
                connection.commit()
                flash('Event added successfully!', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('admin_dashboard'))
            except mysql.connector.Error as err:
                flash('Failed to add event. Please try again.', 'error')
                cursor.close()
                connection.close()
    
    return render_template('add_event.html')

@app.route('/admin/edit_event/<int:event_id>', methods=['GET', 'POST'])
def edit_event(event_id):
    if 'admin_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('admin_login'))
    
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        
        # First, fetch the event data
        cursor.execute("SELECT * FROM events WHERE id = %s", (event_id,))
        event = cursor.fetchone()
        
        if not event:
            cursor.close()
            connection.close()
            flash('Event not found!', 'error')
            return redirect(url_for('admin_dashboard'))
        
        if request.method == 'POST':
            name = request.form['name']
            location = request.form['location']
            price = request.form['price']
            description = request.form['description']
            
            if not all([name, location, price]):
                flash('Name, location, and price are required!', 'error')
                return redirect(url_for('edit_event', event_id=event_id))
            
            try:
                price = float(price)
            except ValueError:
                flash('Price must be a valid number!', 'error')
                return redirect(url_for('edit_event', event_id=event_id))
            
            # Handle file upload
            image_url = event.get('image_url')  # Keep existing image if no new upload
            if 'image' in request.files:
                file = request.files['image']
                if file and file.filename != '':
                    if allowed_file(file.filename):
                        filename = secure_filename(file.filename)
                        # Add timestamp to make filename unique
                        import time
                        timestamp = str(int(time.time()))
                        name_part, ext = filename.rsplit('.', 1)
                        filename = f"{name_part}_{timestamp}.{ext}"
                        
                        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                        file.save(file_path)
                        image_url = f"uploads/{filename}"
                        
                        # Delete old image if it exists and is a local upload
                        if event.get('image_url') and event['image_url'].startswith('uploads/'):
                            old_file_path = os.path.join('static', event['image_url'])
                            if os.path.exists(old_file_path):
                                os.remove(old_file_path)
                    else:
                        flash('Invalid file type. Please upload PNG, JPG, JPEG, GIF, or WEBP files only.', 'error')
                        return redirect(url_for('edit_event', event_id=event_id))
            
            try:
                cursor.execute("""
                    UPDATE events SET name = %s, image_url = %s, location = %s, price = %s, description = %s
                    WHERE id = %s
                """, (name, image_url, location, price, description, event_id))
                connection.commit()
                flash('Event updated successfully!', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('admin_dashboard'))
            except mysql.connector.Error as err:
                flash('Failed to update event. Please try again.', 'error')
                cursor.close()
                connection.close()
        
        cursor.close()
        connection.close()
        return render_template('edit_event.html', event=event)
    
    flash('Event not found!', 'error')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_event/<int:event_id>')
def delete_event(event_id):
    if 'admin_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('admin_login'))
    
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        try:
            # Get event info to delete associated image
            cursor.execute("SELECT image_url FROM events WHERE id = %s", (event_id,))
            event = cursor.fetchone()
            
            # Delete the event
            cursor.execute("DELETE FROM events WHERE id = %s", (event_id,))
            connection.commit()
            
            # Delete associated image file if it's a local upload
            if event and event['image_url'] and event['image_url'].startswith('uploads/'):
                image_path = os.path.join('static', event['image_url'])
                if os.path.exists(image_path):
                    os.remove(image_path)
            
            flash('Event deleted successfully!', 'success')
        except mysql.connector.Error as err:
            flash('Failed to delete event. Please try again.', 'error')
        cursor.close()
        connection.close()
    
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/event/<int:event_id>/registrations')
def view_event_registrations(event_id):
    if 'admin_id' not in session:
        flash('Please login first!', 'error')
        return redirect(url_for('admin_login'))

    connection = get_db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        # Fetch event
        cursor.execute("SELECT * FROM events WHERE id = %s", (event_id,))
        event = cursor.fetchone()
        if not event:
            cursor.close()
            connection.close()
            flash('Event not found!', 'error')
            return redirect(url_for('admin_dashboard'))

        # Fetch registrations
        cursor.execute(
            """
            SELECT id, full_name, email, phone, created_at
            FROM registrations
            WHERE event_id = %s
            ORDER BY created_at DESC
            """,
            (event_id,)
        )
        registrations = cursor.fetchall()
        cursor.close()
        connection.close()

        return render_template('event_registrations.html', event=event, registrations=registrations)

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
