"""
Chat Client - Connects to chat server and handles user input/output
"""
import socket
import threading
import sys
from config import HOST, PORT


class ChatClient:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        self.client_socket = None
        self.username = None
        self.running = False

    def connect(self):
        """Connect to the chat server"""
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.port))
            
            # Receive username request
            response = self.client_socket.recv(1024).decode('utf-8')
            
            if response == "USERNAME":
                self.username = input("Enter your username: ")
                self.client_socket.send(self.username.encode('utf-8'))
                
                # Check if username is taken
                response = self.client_socket.recv(1024).decode('utf-8')
                if response == "USERNAME_TAKEN":
                    print("Username is already taken. Please try again.")
                    self.client_socket.close()
                    return False
                else:
                    print(response)  # Welcome message
                    return True
            else:
                print("Unexpected response from server")
                return False
                
        except ConnectionRefusedError:
            print(f"Could not connect to server at {self.host}:{self.port}")
            print("Make sure the server is running.")
            return False
        except Exception as e:
            print(f"Connection error: {e}")
            return False

    def receive_messages(self):
        """Receive messages from server in a separate thread"""
        try:
            while self.running:
                message = self.client_socket.recv(1024).decode('utf-8')
                if not message:
                    break
                # Handle error messages
                if message.startswith("ERROR:"):
                    print(f"\n{message}\n")
                else:
                    print(message)
        except:
            if self.running:
                print("\nDisconnected from server.")
                self.running = False

    def send_message(self, message):
        """Send message to server"""
        try:
            message_lower = message.strip().lower()
            if message_lower in ['/quit', '/exit']:
                self.client_socket.send("QUIT".encode('utf-8'))
                return False
            elif message_lower == '/help':
                print("\nAvailable commands:")
                print("  /dm <username> <message> - Send direct message to a user")
                print("  /list - Show list of online users")
                print("  /quit or /exit - Disconnect from server")
                print("  /help - Show this help message\n")
                return True
            else:
                self.client_socket.send(message.encode('utf-8'))
                return True
        except:
            print("Error sending message.")
            return False

    def start(self):
        """Start the chat client"""
        if not self.connect():
            return
        
        self.running = True
        
        # Start thread to receive messages
        receive_thread = threading.Thread(target=self.receive_messages)
        receive_thread.daemon = True
        receive_thread.start()
        
        print("\nConnected! Type your messages (type /quit to exit)")
        print("Commands:")
        print("  /dm <username> <message> - Send direct message to a user")
        print("  /list - Show list of online users")
        print("  /quit or /exit - Disconnect from server\n")
        
        try:
            while self.running:
                message = input()
                if not self.send_message(message):
                    break
        except KeyboardInterrupt:
            print("\nDisconnecting...")
        finally:
            self.disconnect()

    def disconnect(self):
        """Disconnect from server"""
        self.running = False
        if self.client_socket:
            try:
                self.client_socket.send("QUIT".encode('utf-8'))
            except:
                pass
            self.client_socket.close()
        print("Disconnected from server.")


def main():
    """Main function to run the client"""
    if len(sys.argv) > 1:
        host = sys.argv[1]
        port = int(sys.argv[2]) if len(sys.argv) > 2 else PORT
        client = ChatClient(host, port)
    else:
        client = ChatClient()
    
    client.start()


if __name__ == "__main__":
    main()

