# Contributing to Chat Application

Thank you for your interest in contributing to the Chat Application project! This document provides guidelines and instructions for contributing.

## How to Contribute

There are many ways to contribute to this project:

- Reporting bugs
- Suggesting new features
- Writing code
- Improving documentation
- Reviewing pull requests
- Helping other users

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YoussefOsama12345/console-chat-app.git
   cd chat_app
   ```
3. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```
   or for bug fixes:
   ```bash
   git checkout -b fix/your-bug-description
   ```

## Development Setup

1. Ensure you have Python 3.6 or higher installed
2. No external dependencies are required (uses only standard library)
3. Test your changes before submitting

## Coding Standards

### Python Style Guide

- Follow PEP 8 style guide
- Use meaningful variable and function names
- Write clear, concise comments and docstrings
- Keep functions focused and small
- Use type hints where appropriate (Python 3.6+)

### Code Formatting

- Use 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Use blank lines to separate functions and classes
- Import statements should be organized (standard library, third-party, local)

### Example

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of the function.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    """
    # Implementation here
    return True
```

## Commit Messages

Write clear, descriptive commit messages:

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests when applicable

### Commit Message Format

```
Short summary (50 chars or less)

More detailed explanatory text, if necessary. Wrap it to about 72
characters or so. In some contexts, the first line is treated as the
subject of the commit and the rest of the text as the body.

- Bullet points are okay, too
- Use a hanging indent

Closes #123
```

## Pull Request Process

1. **Update documentation** if you've changed functionality
2. **Add tests** if you've added new features (when test framework is added)
3. **Ensure your code follows** the project's style guidelines
4. **Update the README.md** if needed
5. **Make sure your changes work** on your local machine
6. **Submit a pull request** with a clear description of your changes

### Pull Request Checklist

- [ ] Code follows the style guidelines
- [ ] Self-review of code has been performed
- [ ] Comments are added for complex code
- [ ] Documentation is updated
- [ ] No new warnings are generated
- [ ] Changes are tested locally
- [ ] Commit messages are clear and descriptive

## Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: Steps to reproduce the behavior
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Screenshots**: If applicable, add screenshots
6. **Environment**: 
   - OS and version
   - Python version
   - Any other relevant information

### Bug Report Template

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
- OS: [e.g. Windows 10, Linux Ubuntu 20.04]
- Python version: [e.g. 3.8.5]
- Application version: [e.g. 1.0.0]

**Additional context**
Add any other context about the problem here.
```

## Suggesting Features

When suggesting features, please include:

1. **Feature Description**: Clear description of the feature
2. **Use Case**: Why this feature would be useful
3. **Possible Implementation**: Any ideas on how to implement it (optional)
4. **Alternatives**: Any alternative solutions you've considered

### Feature Request Template

```markdown
**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is.

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.
```

## Code Review Process

1. All submissions require review before merging
2. Address review comments promptly
3. Be open to feedback and suggestions
4. Maintain a respectful and professional tone

## Areas for Contribution

### High Priority
- Message framing protocol (handle messages > 1024 bytes)
- Thread-safe operations
- Better exception handling
- Input validation
- File-based logging
- Configuration management

### Medium Priority
- Authentication system
- TLS/SSL encryption
- Database integration
- GUI client interface
- Message history

### Low Priority
- Advanced features (rooms, file sharing)
- WebSocket support
- Plugin system

## Testing

Currently, testing is done manually. When adding new features:

1. Test with multiple clients
2. Test error scenarios
3. Test edge cases
4. Verify backward compatibility

## Documentation

When contributing code:

- Update docstrings for new functions/classes
- Update README.md if adding new features
- Add comments for complex logic
- Update this CONTRIBUTING.md if needed

## Questions?

If you have questions about contributing:

- Open an issue with the `question` label
- Check existing issues and discussions
- Review the codebase and documentation

## Code of Conduct

This project adheres to a Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Thank You!

Your contributions make this project better for everyone. Thank you for taking the time to contribute!

