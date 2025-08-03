import socket
import pyaudio
import pickle
import struct

host_ip = '192.168.0.--'  # Replace with RECEIVER IP
port = 5000

p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16,
                channels=1,
                rate=44100,
                input=True,
                frames_per_buffer=1024)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((host_ip, port))

try:
    while True:
        data = stream.read(1024)
        message = pickle.dumps(data)
        message_size = struct.pack("Q", len(message))
        client_socket.sendall(message_size + message)

except KeyboardInterrupt:
    print("Streaming stopped by user")

finally:
    client_socket.close()
    stream.stop_stream()
    stream.close()
    p.terminate()
