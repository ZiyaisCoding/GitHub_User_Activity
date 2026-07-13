import sys
import json
import urllib.request
import urllib.error
EVENT_MEANINGS = {
    "CreateEvent": "Created a branch or tag in",
    "CommitCommentEvent": "Commented on a commit in",
    "DeleteEvent": "Deleted a branch or tag from",
    "DiscussionEvent": "Created a discussion in",
    "ForkEvent": "Forked",
    "GollumEvent": "Created or updated a wiki page in",
    "IssueCommentEvent": "Commented on an issue or pull request in",
    "IssuesEvent": "Performed issue activity in",
    "MemberEvent": "Added a repository collaborator to",
    "PublicEvent": "Made the repository public:",
    "PullRequestEvent": "Performed pull request activity in",
    "PullRequestReviewEvent": "Reviewed a pull request in",
    "PullRequestReviewCommentEvent": "Commented on a pull request review in",
    "PushEvent": "Pushed commits to",
    "ReleaseEvent": "Performed release activity in",
    "WatchEvent": "Starred"
}
def format_event(event):
    event_type = event["type"]
    repo = event["repo"]["name"]

    action = EVENT_MEANINGS.get(event_type)

    if action is None:
        return f"Performed {event_type} activity in {repo}."

    return f"{action} {repo}."

def fetch_user_events(username):
    url = f"https://api.github.com/users/{username}/events"
    req = urllib.request.Request(
        url, 
        headers={"User-Agent": "Python-Inbuilt-API-Client"}
    )
    try:
        with urllib.request.urlopen(req) as response:
            raw_data = response.read()
            user_events = json.loads(raw_data)
            return user_events

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Error: The user '{username}' was not found on GitHub.")
        else:
            print(f"HTTP Error {e.code}: {e.reason}")
        return None
            
    except urllib.error.URLError as e:
        print(f"Network Connection Failed: {e.reason}")
        return None

    except json.JSONDecodeError:
        print("Error: Failed to decode GitHub API response.")
        return None

def main():
    if len(sys.argv) < 2:
        print("No Username provided.")
        return
    
    username = sys.argv[1]
    username = username.strip()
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
        print(activity)

    
if __name__ == "__main__":
    main()