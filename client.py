import zmq 
import json 
import os

PORT = 1740
TEST_DIR = str(os.getcwd())

def main():
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect(f"tcp://localhost:{PORT}")
    socket.send_json({
        "command": "convert",
        "input" : "photo.jpg",
        "quality" : "low",
        "directory": TEST_DIR,
        "name" : "converted!"
    })
    response = socket.recv_json()
    print(f"Received reply: {response}") 

if __name__ == "__main__":
    main()