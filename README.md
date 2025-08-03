# Simple LAN VoIP Application

This application is a **Python-based one-way Voice over IP (VoIP)** system using a **Client/Server architecture**. It allows real-time audio streaming over a Local Area Network (LAN) using TCP sockets and PyAudio.

---

## 🧠 Overview

- **Server**: Listens for incoming audio streams and plays them back in real-time.
- **Client**: Captures audio from the microphone and sends it to the server continuously.

> 🔊 One-way audio transmission from client to server.

---

## 📁 Project Structure

VOIP/
├── receiver.py # Server-side script
├── sender.py # Client-side script


---

## 🔧 Requirements

Install Python dependencies:

```bash
pip install pyaudio


If you face issues installing pyaudio, try:
pip install pipwin
pipwin install pyaudio
```
 Cloning the Repository
To clone and run this project:

git clone https://github.com/yourusername/voip-project.git
cd voip-project

(Replace with your actual GitHub repo URL)

🖥️ Server Instructions (receiver.py)
Open receiver.py

Set host_ip to the server’s local IP address

Run the server:
python receiver.py

 Client Instructions (sender.py)
Open sender.py

Set host_ip to match the server's IP address

Run the client:
python sender.py


Network Requirements
Both server and client must be on the same LAN (Wi-Fi or Ethernet)

Ensure port 5000 is allowed through any firewall

Use static IPs for stability

 Server Description
The server is the central node for voice playback:

Listens on a TCP socket

Receives and plays audio using PyAudio

Should have a stable connection and decent hardware

🖥️ Optional: Use a Raspberry Pi or always-on machine for reliability


🎧 Client Description
The client:

Captures audio via microphone in real-time

Sends it to the server over TCP

Lightweight and resource-efficient

🚀 Future Scope
🔁 Two-way audio streaming

🎚️ Noise reduction and compression

🖼️ Graphical interface (GUI)

🧩 Multi-client support


📜 License
This project is for educational use only. Feel free to expand or modify it.


---

Let me know when your repo is ready, and I can tailor the link inside the `git clone` section with your actual GitHub username/project name.
