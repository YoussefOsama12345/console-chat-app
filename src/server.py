"""
Chat Server - Handles multiple client connections and message broadcasting
"""
import socket
import threading
from datetime import datetime
from config import HOST, PORT
from utils import format_message, log_message


class ChatServer:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        self.clients = []
        self.usernames = []
        self.username_to_socket = {}  # Map username to socket for DM
        self.server_socket = None
        self.running = False

    def start(self):
        """Start the chat server"""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen()
            self.running = True
            
            print(f"Server started on {self.host}:{self.port}")
            print("Waiting for clients...")
            
            while self.running:
                client_socket, address = self.server_socket.accept()
                print(f"New connection from {address}")
                
                # Request username from client
                client_socket.send("USERNAME".encode('utf-8'))
                username = client_socket.recv(1024).decode('utf-8')
                
                if username in self.usernames:
                    client_socket.send("USERNAME_TAKEN".encode('utf-8'))
                    client_socket.close()
                    continue
                
                self.usernames.append(username)
                self.clients.append(client_socket)
                self.username_to_socket[username] = client_socket
                
                # Send welcome message
                welcome_msg = f"{username} joined the chat!"
                self.broadcast(welcome_msg, client_socket)
                client_socket.send("Connected to server!".encode('utf-8'))
                
                # Start thread for this client
                thread = threading.Thread(
                    target=self.handle_client,
                    args=(client_socket, address, username)
                )
                thread.daemon = True
                thread.start()
                
                print(f"Active connections: {len(self.clients)}")
                
        except Exception as e:
            print(f"Server error: {e}")
        finally:
            self.stop()

    def handle_client(self, client_socket, address, username):
        """Handle messages from a client"""
        try:
            while self.running:
                message = client_socket.recv(1024).decode('utf-8')
                
                if not message:
                    break
                
                if message.startswith("QUIT"):
                    break
                
                # Check if it's a direct message
                if message.startswith("/dm "):
                    parts = message[4:].split(" ", 1)  # Remove "/dm " and split
                    if len(parts) == 2:
                        target_username = parts[0]
                        dm_message = parts[1]
                        self.send_dm(username, target_username, dm_message, client_socket)
                    else:
                        error_msg = "Invalid DM format. Use: /dm username message"
                        client_socket.send(f"ERROR: {error_msg}".encode('utf-8'))
                elif message.startswith("/list"):
                    # Send list of online users
                    users_list = ", ".join(self.usernames)
                    client_socket.send(f"Online users: {users_list}".encode('utf-8'))
                else:
                    # Broadcast message to all clients
                    formatted_msg = f"{username}: {message}"
                    self.broadcast(formatted_msg, client_socket)
                    log_message(username, message, address)
                
        except Exception as e:
            print(f"Error handling client {username}: {e}")
        finally:
            self.remove_client(client_socket, username)

    def send_dm(self, sender_username, target_username, message, sender_socket):
        """Send direct message to a specific user"""
        if target_username not in self.username_to_socket:
            error_msg = f"User '{target_username}' is not online or doesn't exist."
            sender_socket.send(f"ERROR: {error_msg}".encode('utf-8'))
            return
        
        if target_username == sender_username:
            error_msg = "You cannot send a DM to yourself."
            sender_socket.send(f"ERROR: {error_msg}".encode('utf-8'))
            return
        
        target_socket = self.username_to_socket[target_username]
        
        try:
            # Send to recipient
            dm_to_recipient = f"[DM from {sender_username}]: {message}"
            formatted_dm = format_message(dm_to_recipient)
            target_socket.send(formatted_dm.encode('utf-8'))
            
            # Send confirmation to sender
            dm_to_sender = f"[DM to {target_username}]: {message}"
            formatted_confirmation = format_message(dm_to_sender)
            sender_socket.send(formatted_confirmation.encode('utf-8'))
            
            # Log to server
            print(f"[DM] {sender_username} -> {target_username}: {message}")
            
        except Exception as e:
            error_msg = f"Failed to send DM to {target_username}."
            sender_socket.send(f"ERROR: {error_msg}".encode('utf-8'))
            print(f"Error sending DM: {e}")

    def broadcast(self, message, sender_socket):
        """Broadcast message to all clients except sender"""
        formatted = format_message(message)
        disconnected_clients = []
        
        for client in self.clients:
            try:
                if client != sender_socket:
                    client.send(formatted.encode('utf-8'))
            except (socket.error, OSError):
                # Client disconnected
                disconnected_clients.append(client)
        
        # Remove disconnected clients
        for client in disconnected_clients:
            self.clients.remove(client)
        
        # Print to server console
        print(formatted)

    def remove_client(self, client_socket, username):
        """Remove client from server"""
        if client_socket in self.clients:
            self.clients.remove(client_socket)
        if username in self.usernames:
            self.usernames.remove(username)
        if username in self.username_to_socket:
            del self.username_to_socket[username]
        
        leave_msg = f"{username} left the chat!"
        self.broadcast(leave_msg, client_socket)
        client_socket.close()
        print(f"{username} disconnected. Active connections: {len(self.clients)}")

    def stop(self):
        """Stop the server"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print("Server stopped.")


def main():
    """Main function to run the server"""
    server = ChatServer()
    try:
        server.start()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop()


if __name__ == "__main__":
    main()

