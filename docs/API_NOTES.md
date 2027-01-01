# GitHub API Notes

## 1. GitHub REST API

The GitHub REST API allows applications to interact with
GitHub resources programmatically.

RepoMind uses this API to retrieve repository information
and source code.

## 2. Repository Metadata Endpoint

**Endpoint:**

GET https://api.github.com/repos/{owner}/{repo}

**Purpose:**

Retrieve metadata about a specific GitHub repository.

**Example:**

https://api.github.com/repos/psf/requests

**Important response fields:**

- name: Repository name
- description: Repository description
- stargazers_count: Number of stars
- language: Primary programming language

## 3. HTTP Headers

RepoMind can use headers to specify the expected
response format and GitHub API version.

## 4. Error Handling

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 403 | Forbidden or rate limit exceeded |
| 404 | Repository not found or inaccessible |

Network errors and request timeouts are handled
using Python Requests exceptions.