# RepoMind – Learning Log

## Milestone 1: GitHub API Fundamentals

### 1. REST APIs
Learned how REST APIs allow applications to communicate with external services using HTTP requests.

### 2. GET Requests
Used Python's `requests` library to send GET requests to the GitHub REST API.

```python
response = requests.get(url)
```

### 3. JSON Responses
Learned how to convert an API response into a Python dictionary using:

```python
data = response.json()
```

Accessed repository information such as its name, description, star count, and primary programming language.

### 4. URL Parsing
Used Python's `urllib.parse` module to extract the repository path from a GitHub URL.

```python
parsed = urlparse(repo_url)
owner_repo = parsed.path.strip("/")
```

### 5. URL Validation
Validated the URL's scheme, domain, and path structure before constructing the API endpoint.

### 6. HTTP Status Codes
Learned to check response status codes before accessing response data.

- 200 – Successful request
- 403 – Forbidden or rate limit exceeded
- 404 – Repository not found or inaccessible

### 7. Error Handling
Used Python exception handling to manage:
- Request timeouts
- Connection errors
- Other request-related exceptions

### 8. Request Timeouts
Used `timeout=10` to prevent the application from waiting indefinitely for a response.

## Outcome

Implemented a basic GitHub repository metadata fetcher that accepts a repository URL dynamically, validates its format, retrieves metadata, and handles common API and network errors.