from flask import Flask
from controllers.note_controller import NoteController
from controllers.user_controller import UserController

app = Flask(__name__)

# Initialize controllers
note_controller = NoteController()
user_controller = UserController()

# Define routes
@app.route('/notes', methods=['GET', 'POST'])
def manage_notes():
    return note_controller.handle_request()

@app.route('/user', methods=['GET', 'POST'])
def manage_user():
    return user_controller.handle_request()

if __name__ == '__main__':
    app.run(debug=True)