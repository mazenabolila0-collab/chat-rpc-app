import sys
import threading
import time
import xmlrpc.client

class ChatClient:
    def __init__(self, server_url, username):
        self.proxy = xmlrpc.client.ServerProxy(server_url, allow_none=True)
        self.username = username
        self.last_message_index = 0
        self.running = True

    def poll_messages(self):
        while self.running:
            try:
                messages, new_total = self.proxy.get_messages(self.last_message_index)
                if messages:
                    for msg in messages:
                        if not msg.startswith(f"{self.username}:"):
                            print(f"\r{msg}\n> ", end="")
                    self.last_message_index = new_total
            except Exception as e:
                print(f"\n[Error connecting to server]: {e}")
                break
            time.sleep(1)

    def start(self):
        if not self.proxy.connect(self.username):
            print("Username already taken or connection failed.")
            return

        print(f"Connected to chat as {self.username}. Type your messages below:")
        
        t = threading.Thread(target=self.poll_messages, daemon=True)
        t.start()

        try:
            while self.running:
                sys.stdout.write("> ")
                sys.stdout.flush()
                msg = sys.stdin.readline().strip()
                if msg.lower() == "/exit":
                    break
                if msg:
                    self.proxy.send_message(self.username, msg)
        except KeyboardInterrupt:
            pass
        finally:
            self.running = False
            try:
                self.proxy.disconnect(self.username)
            except:
                pass
            print("\nDisconnected.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        username = input("Enter your username: ").strip()
    else:
        username = sys.argv[1]
        
    client = ChatClient("http://localhost:8000/", username)
    client.start()
    