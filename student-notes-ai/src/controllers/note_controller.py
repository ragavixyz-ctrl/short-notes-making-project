class NoteController:
    def __init__(self, note_service):
        self.note_service = note_service

    def create_note(self, title, content, files):
        # Logic to create a new note
        return self.note_service.save_note(title, content, files)

    def get_notes(self):
        # Logic to retrieve all notes
        return self.note_service.fetch_all_notes()

    def get_note_by_id(self, note_id):
        # Logic to retrieve a specific note by ID
        return self.note_service.fetch_note_by_id(note_id)

    def update_note(self, note_id, title, content, files):
        # Logic to update an existing note
        return self.note_service.update_note(note_id, title, content, files)

    def delete_note(self, note_id):
        # Logic to delete a note
        return self.note_service.remove_note(note_id)