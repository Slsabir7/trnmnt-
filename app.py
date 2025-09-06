from flask import Flask, render_template, request, redirect, jsonify, send_from_directory
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # 2MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

teams = []  # You can replace this with a database later

# Allow only image files
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    team_name = request.form.get('teamName')
    captain_name = request.form.get('captainName')
    players = request.form.get('players')
    file = request.files.get('teamLogo')

    if not all([team_name, captain_name, players, file]):
        return jsonify({'status': 'error', 'message': 'All fields are required'}), 400

    if not allowed_file(file.filename):
        return jsonify({'status': 'error', 'message': 'Invalid image format'}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    team_data = {
        'teamName': team_name,
        'captainName': captain_name,
        'players': players.splitlines(),
        'logoUrl': f"/static/uploads/{filename}"
    }

    teams.append(team_data)
    return jsonify({'status': 'success', 'message': 'Team registered successfully'}), 200

@app.route('/teams', methods=['GET'])
def get_teams():
    return jsonify(teams)

if __name__ == '__main__':
    if not os.path.exists('static/uploads'):
        os.makedirs('static/uploads')
    app.run(debug=True)
