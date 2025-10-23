# Student Notes AI

This project is designed to help students manage their notes efficiently by allowing them to upload files, PDF links, and YouTube video links. The application utilizes AI to generate short notes or summaries based on the uploaded content.

## Project Structure

```
student-notes-ai
├── src
│   ├── app.py
│   ├── controllers
│   │   ├── note_controller.py
│   │   └── user_controller.py
│   ├── models
│   │   ├── note.py
│   │   └── user.py
│   ├── services
│   │   ├── file_service.py
│   │   └── ai_service.py
│   ├── templates
│   │   ├── dashboard.html
│   │   └── upload.html
│   └── static
│       ├── css
│       └── js
├── storage
│   ├── notes
│   ├── pdfs
│   └── uploads
├── requirements.txt
├── config.py
└── README.md
```

## Features

- **User Management**: Registration, login, and profile management.
- **Note Management**: Create, retrieve, and manage notes.
- **File Uploads**: Upload notes, PDFs, and links to YouTube videos.
- **AI Summarization**: Generate short notes or summaries from uploaded content.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd student-notes-ai
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python src/app.py
   ```
2. Access the application in your web browser at `http://localhost:5000`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License.