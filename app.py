import sys
import json
import urllib.request
import urllib.error


EVENT_MEANINGS = {
    "CommitCommentEvent": "Commented on a commit in",
    "DiscussionEvent": "Created a discussion in",
    "ForkEvent": "Forked",
    "GollumEvent": "Created or updated a wiki page in",
    "IssueCommentEvent": "Commented on an issue or pull request in",
    "MemberEvent": "Added a repository collaborator to",
    "PublicEvent": "Made the repository public:",
    "PullRequestReviewEvent": "Reviewed a pull request in",
    "PullRequestReviewCommentEvent": (
        "Commented on a pull request review in"
    ),
    "PushEvent": "Pushed commits to",
    "ReleaseEvent": "Performed release activity in",
}


PAYLOAD_FIELDS = {
    "CreateEvent": ("ref_type", "ref"),
    "DeleteEvent": ("ref_type", "ref"),
    "IssuesEvent": ("action",),
    "PullRequestEvent": ("action",),
    "WatchEvent": ("action",),
}


def format_event(event):
    try:
        event_type = event["type"]
        repo = event["repo"]["name"]
        payload = event["payload"]

        fields = PAYLOAD_FIELDS.get(event_type, ())

        payload_data = {
            field: payload.get(field)
            for field in fields
        }

        if event_type == "CreateEvent":
            return (
                f"Created {payload_data['ref_type']} "
                f"'{payload_data['ref']}' in {repo}."
            )

        if event_type == "DeleteEvent":
            return (
                f"Deleted {payload_data['ref_type']} "
                f"'{payload_data['ref']}' from {repo}."
            )

        if event_type == "IssuesEvent":
            action = payload_data["action"]

            if action is None:
                return None

            return f"{action.capitalize()} an issue in {repo}."

        if event_type == "PullRequestEvent":
            action = payload_data["action"]

            if action is None:
                return None

            return f"{action.capitalize()} a pull request in {repo}."

        if event_type == "WatchEvent":
            return f"Starred {repo}."

        action = EVENT_MEANINGS.get(event_type)

        if action is None:
            return f"Performed {event_type} activity in {repo}."

        return f"{action} {repo}."

    except (KeyError, TypeError, AttributeError):
        return None


def fetch_user_events(username):
    url = f"https://api.github.com/users/{username}/events"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Python-Inbuilt-API-Client"},
    )

    try:
        with urllib.request.urlopen(request) as response:
            raw_data = response.read()
            user_events = json.loads(raw_data)

        if not isinstance(user_events, list):
            print("Error: Unexpected GitHub API response.")
            return None

        return user_events

    except urllib.error.HTTPError as error:
        if error.code == 404:
            print(
                f"Error: The user '{username}' "
                "was not found on GitHub."
            )
        else:
            print(f"HTTP Error {error.code}: {error.reason}")

        return None

    except urllib.error.URLError as error:
        print(f"Network Connection Failed: {error.reason}")
        return None

    except json.JSONDecodeError:
        print("Error: Failed to decode GitHub API response.")
        return None


def main():
    if len(sys.argv) != 2:
        print('Usage: python3 app.py "username"')
        return

    username = sys.argv[1].strip()

    if not username:
        print('Usage: python3 app.py "username"')
        return

    user_events = fetch_user_events(username)

    if user_events is None:
        return

    if not user_events:
        print(f"No recent activity found for '{username}'.")
        return

    for event in user_events:
        activity = format_event(event)

        if activity is None:
            continue

        print(activity)


if __name__ == "__main__":
    main()