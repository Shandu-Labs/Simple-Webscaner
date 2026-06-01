This project is a Python-based tool designed to identify whether directory listing is enabled on a web server. Directory listing occurs when a server displays the contents of a directory instead of serving a default page, potentially exposing sensitive files and information.

The tool sends an HTTP request to a target website and analyzes the server's response to determine whether directory listing is active. It provides a simple example of how web applications can be assessed for common security misconfigurations.


Features
Accepts user-supplied target URLs
Sends HTTP requests using the Requests library
Analyzes HTTP responses for directory listing indicators
Handles connection errors and exceptions gracefully
Provides clear output indicating whether directory listing is detected


Technologies used
Python 3
Requests Library
HTTP Protocol

Skill Demonstrated
Web application security fundamentals
HTTP request and response analysis
Python function development
Exception handling and error management
User input processing
Security assessment automation
Basic vulnerability identification techniques
