# Hotel Voice Assistant

An AI-powered voice assistant designed for hotel reception tasks. This bot handles customer queries, room availability checks, bookings, and FAQs using advanced Speech-to-Text (STT), Large Language Models (LLM), and Text-to-Speech (TTS) technologies.

## Features

- **Real-time Speech-to-Text**: Utilizes Deepgram for accurate and fast transcription of user voice.
- **Intelligent Conversations**: Powered by OpenAI (GPT-3.5/4), Groq (Mixtral), and Cohere for natural language understanding and generation.
- **Natural Text-to-Speech**: Uses PlayHT and SoundDevice for realistic voice output.
- **Hotel Management Flows**:
  - **Room Availability**: Checks database for room availability based on dates and guest count.
  - **Booking**: Handles room reservation requests.
  - **FAQs**: Answers general questions about hotel policies, amenities, and services.
  - **Reservation Management**: Modification and cancellation of bookings.
- **Database Integration**: Logs conversations and retrieves data from MongoDB.

## Prerequisites

- Python 3.8+
- MongoDB (Atlas or local)
- API Keys for:
  - Deepgram
  - OpenAI
  - Groq
  - Cohere
  - PlayHT (User ID and API Key)
  - Perplexity (optional, if used)

## Installation

1.  **Clone the repository** (or download the source code).

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

    *Note: You may need to install PortAudio separately for `pyaudio` and `sounddevice` to work (e.g., `brew install portaudio` on Mac, or via apt on Linux).*

3.  **Environment Setup**:
    Create a `.env` file in the root directory with the following variables:

    ```env
    DEEPGRAM_API_KEY=your_deepgram_key
    OPENAI_API_KEY_GPT=your_openai_key
    GROQ_API_KEY=your_groq_key
    COHERE_API_KEY=your_cohere_key
    MONGODB_URI=your_mongodb_connection_string
    PLAYHT_USER_ID=your_playht_user_id
    PLAYHT_API_KEY=your_playht_api_key
    PPLX_API_KEY=your_perplexity_key
    ```

## Usage

Run the main application:

```bash
python main.py
```

The bot will start listening for audio input. Ensure your microphone is active.

## Project Structure

- `main.py`: Entry point for the application.
- `components/`: Contains modules for different functionalities (STT, TTS, LLM interaction).
- `assets/`: Contains audio assets, prompts, and data files.
- `data.json`: Sample data for FAQs.
- `room.json`: Sample data for room availability.

## Contributing

1.  Fork the repository.
2.  Create a feature branch.
3.  Commit your changes.
4.  Push to the branch.
5.  Create a Pull Request.

## License

[MIT License](LICENSE)
