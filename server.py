from xmlrpc.server import SimpleXMLRPCServer
import threading

class ChatServer:
    def __init__(self):
        self.clients = []
        self.messages = []
        self.lock = threading.Lock()

    def connect(self, username):
        with self.lock:
            if username not in self.clients:
                self.clients.append(username)
                join_msg = f"*** {username} has joined the chat. ***"
                self.messages.append(join_msg)
                print(join_msg)
                return True
            return False

    def disconnect(self, username):
        with self.lock:
            if username in self.clients:
                self.clients.remove(username)
                leave_msg = f"*** {username} has left the chat. ***"
                self.messages.append(leave_msg)
                print(leave_msg)
                return True
            return False

    def send_message(self, username, message):
        with self.lock:
            formatted_msg = f"{username}: {message}"
            self.messages.append(formatted_msg)
            print(formatted_msg)
            return True

    def get_messages(self, last_index):
        with self.lock:
            new_messages = self.messages[last_index:]
            return new_messages, len(self.messages)

if __name__ == "__main__":
    server = SimpleXMLRPCServer(("localhost", 8000), allow_none=True)
    print("RPC Chat Server is running on port 8000...")
    
    chat_server = ChatServer()
    server.register_instance(chat_server)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer shutting down...")
        