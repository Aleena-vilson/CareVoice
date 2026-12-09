# CareVoice – AI-Powered Elderly Voice Assistant

## Project Overview

CareVoice is an AI-powered voice assistant designed to support elderly individuals through voice-based interaction and assistance.

The system aims to make everyday interactions easier by providing voice responses, recognising spoken commands, supporting medication-related functionality and helping users contact caregivers during emergencies.

## Key Features

1. Voice interaction using microphone input.
2. Speech recognition using OpenAI Whisper.
3. Voice responses to user commands.
4. Time and date assistance.
5. Greeting recognition.
6. Emergency command detection.
7. Caregiver email notifications.
8. Medication-related functionality.
9. Caregiver dashboard.
10. Database integration.

## Technologies Used

- Python
- OpenAI Whisper
- Speech Recognition
- Text-to-Speech
- FFmpeg
- SQLite
- Email Notifications

## Project Structure

- app.py
- assistant.py
- assistant_logic.py
- caregiver_dashboard.py
- database.py
- init_db.py
- medication.py
- notifications.py
- test_voice.py
- webapp.py
- requirements.txt
- packages.txt
- pages/

## Installation and Setup

### 1. Clone the repository

    git clone https://github.com/Aleena-vilson/CareVoice.git

### 2. Navigate to the project directory

    cd CareVoice

### 3. Create a virtual environment

    python -m venv venv

### 4. Activate the environment (Windows)

    venv\Scripts\activate

### 5. Install dependencies

    pip install -r requirements.txt

### 6. Configure environment variables

Configure the required environment variables before running the application. Do not upload passwords or secret credentials.

## Future Improvements

- Real-time scheduled medication reminders.
- Improved speech recognition.
- Enhanced caregiver communication.
- Additional accessibility features.
- Improved emergency response functionality.

## Project Purpose

This project was developed as part of an MSc Computer Science academic project to explore the use of artificial intelligence, speech recognition and voice-based interfaces to support elderly individuals.
