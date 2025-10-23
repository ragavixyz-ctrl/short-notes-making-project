class Note:
    def __init__(self, title, content, files=None):
        self.title = title
        self.content = content
        self.files = files if files is not None else []

    def add_file(self, file_path):
        self.files.append(file_path)

    def remove_file(self, file_path):
        if file_path in self.files:
            self.files.remove(file_path)

    def __repr__(self):
        return f"Note(title={self.title}, content={self.content}, files={self.files})"