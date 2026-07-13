# GitHub User Activity CLI

A simple command-line application built with Python that fetches and displays the recent public activity of a GitHub user.

The application uses the GitHub Events API and Python's standard library. No external libraries or frameworks are required.

## Project URL

https://roadmap.sh/projects/github-user-activity

## Features

* Fetch recent public GitHub activity
* Display activity directly in the terminal
* Format GitHub events into human-readable messages
* Extract useful event-specific payload data
* Handle invalid or nonexistent GitHub users
* Handle HTTP and network errors
* Detect invalid JSON API responses
* Validate CLI arguments
* Skip malformed or unexpected events gracefully
* No external dependencies

## Requirements

* Python 3
* Internet connection

## Installation

Clone the repository:

```bash
git clone git@github.com:ZiyaisCoding/GitHub_User_Activity.git
```

Move into the project directory:

```bash
cd GitHub_User_Activity
```

No external dependencies need to be installed.

## Usage

Run the application with a GitHub username:

```bash
python3 app.py <username>
```

Example:

```bash
python3 app.py ZiyaisCoding
```

Example output:

```text
Pushed commits to ZiyaisCoding/GitHub_User_Activity.
Created branch 'main' in ZiyaisCoding/GitHub_User_Activity.
Pushed commits to ZiyaisCoding/Task_Tracker.
Created branch 'main' in ZiyaisCoding/freecodecamp.
```

## Supported GitHub Events

The application can display activity for GitHub event types including:

* `CommitCommentEvent`
* `CreateEvent`
* `DeleteEvent`
* `DiscussionEvent`
* `ForkEvent`
* `GollumEvent`
* `IssueCommentEvent`
* `IssuesEvent`
* `MemberEvent`
* `PublicEvent`
* `PullRequestEvent`
* `PullRequestReviewEvent`
* `PullRequestReviewCommentEvent`
* `PushEvent`
* `ReleaseEvent`
* `WatchEvent`

Event-specific payload data is used where useful to produce more descriptive output.

For example:

```text
Created branch 'main' in user/repository.
Opened an issue in user/repository.
Closed a pull request in user/repository.
Starred user/repository.
```

Unknown event types fall back to a generic activity message.

## API

The application fetches recent public events using the GitHub Events API endpoint:

```text
https://api.github.com/users/<username>/events
```

The HTTP request is made using Python's built-in `urllib` module.

## Error Handling

The CLI handles:

* Missing usernames
* Empty or whitespace-only usernames
* Extra command-line arguments
* Nonexistent GitHub users
* HTTP errors
* Network failures
* Invalid JSON responses
* Unexpected API response structures
* Malformed event data

Malformed individual events are skipped so that valid activity can still be displayed.

## Testing

The project includes a shell-based integration test script.

Make the script executable:

```bash
chmod +x test.sh
```

Run the tests:

```bash
./test.sh
```

The test script checks CLI argument validation, valid GitHub users, nonexistent users, special-character input, multiple arguments, and username case variation.

> The integration tests use the live GitHub API and require an internet connection.

## Built With

* Python
* `urllib`
* JSON
* Bash
* Git

## Project Goal

This project was built to practice working with REST APIs, HTTP requests, JSON data, command-line arguments, error handling, external API structures, and CLI application development using Python's standard library.
