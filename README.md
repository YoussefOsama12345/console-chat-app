# Chat Application

A simple, real-time chat application built with Python using TCP sockets. This application allows multiple users to connect to a server and communicate via text messages in real-time.

## Features

- **Real-time Messaging**: Send and receive messages instantly
- **Direct Messages**: Private messaging between users using `/dm` command
- **User List**: View all online users with `/list` command
- **Multi-client Support**: Server handles multiple concurrent connections
- **Message Timestamps**: All messages are timestamped
- **Simple Commands**: Easy-to-use command interface

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YoussefOsama12345/console-chat-app.git
cd chat_app
```

2. No additional installation required - the application uses only Python standard library modules.

## Usage

### Starting the Server

1. Navigate to the project directory:
```bash
cd src
```

2. Run the server:
```bash
python server.py
```

The server will start on `localhost:5555` by default. You should see:
```
Server started on localhost:5555
Waiting for clients...
```

### Starting a Client

1. In a new terminal, navigate to the `src` directory:
```bash
cd src
```

2. Run the client:
```bash
python client.py
```

3. Enter your username when prompted.

4. Start chatting!

### Connecting to a Remote Server

To connect to a server on a different host or port:
```bash
python client.py <host> <port>
```

Example:
```bash
python client.py 192.168.1.100 5555
```

## Commands

The following commands are available in the chat client:

- `/help` - Show available commands
- `/list` - Show list of online users
- `/dm <username> <message>` - Send a direct message to a specific user
- `/quit` or `/exit` - Disconnect from the server

## Configuration

You can modify the server host and port in `src/config.py`:

```python
HOST = 'localhost'  # Server host address
PORT = 5555         # Server port number
```

## Project Structure

```
chat_app/
├── src/
│   ├── __init__.py
│   ├── server.py      # Chat server implementation
│   ├── client.py      # Chat client implementation
│   ├── config.py      # Configuration settings
│   └── utils.py       # Utility functions
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── .gitignore
└── requirements.txt
```

## How It Works

### Server
- Listens for incoming connections on a specified port
- Manages multiple client connections using threads
- Handles message broadcasting to all clients
- Supports direct messaging between users
- Maintains a list of connected users

### Client
- Connects to the server
- Sends messages to the server
- Receives messages from other clients in real-time
- Handles user commands locally and remotely

## Examples

### Example 1: Basic Chat
```
Server Terminal:
Server started on localhost:5555
Waiting for clients...
New connection from ('127.0.0.1', 54321)
Active connections: 1

Client Terminal:
Enter your username: Alice
Connected to server!
Connected! Type your messages (type /quit to exit)
Hello everyone!
```

### Example 2: Direct Message
```
/dm Bob Hi Bob, how are you?
[DM to Bob]: Hi Bob, how are you?
```

### Example 3: List Users
```
/list
Online users: Alice, Bob, Charlie
```

## Troubleshooting

### Connection Refused Error
- Make sure the server is running before starting the client
- Check that the host and port are correct
- Ensure no firewall is blocking the connection

### Username Already Taken
- Choose a different username
- The username must be unique on the server

### Server Not Responding
- Check if the server process is still running
- Verify the server port is not being used by another application
- Check server logs for errors

## Limitations

- Messages are limited to 1024 bytes
- No message persistence (messages are lost when server restarts)
- No user authentication
- No encryption (messages sent in plain text)
- No message history

## Future Enhancements

- Message encryption (TLS/SSL)
- User authentication and registration
- Message persistence and history
- File sharing capabilities
- Private chat rooms
- GUI client interface
- WebSocket support
- Rate limiting and spam protection

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## Code of Conduct

This project adheres to a Code of Conduct. Please read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Authors

- Your Name - Initial work

## Acknowledgments

- Built with Python standard library
- Inspired by classic IRC and chat applications

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Version

Current version: 1.0.0
