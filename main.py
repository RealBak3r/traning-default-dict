from collections import defaultdict


commits = [
    {"author": "alice", "message": "fix login bug", "files": ["auth.py", "login.py"], "day": "Mon"},
    {"author": "bob", "message": "add new feature", "files": ["feature.py", "tests.py", "docs.md"], "day": "Tue"},
    {"author": "alice", "message": "refactor auth module", "files": ["auth.py"], "day": "Wed"},
    {"author": "charlie", "message": "fix typo", "files": ["README.md"], "day": "Wed"},
    {"author": "bob", "message": "fix test bug", "files": ["tests.py"], "day": "Thu"},
    {"author": "alice", "message": "add login tests", "files": ["tests.py", "login.py"], "day": "Fri"},
    {"author": "bob", "message": "update docs", "files": ["docs.md", "README.md"], "day": "Fri"},
    {"author": "charlie", "message": "add feature tests", "files": ["tests.py", "feature.py"], "day": "Sat"},
    {"author": "alice", "message": "fix auth bug", "files": ["auth.py"], "day": "Sat"},
    {"author": "bob", "message": "refactor feature", "files": ["feature.py"], "day": "Sun"},
]




def info_fetcher(datas):
    commit_per_author = defaultdict(int)
    file_per_author = defaultdict(set)
    commits_per_day = defaultdict(int)
    word_freq = defaultdict(int)
    unique_file = set()
    for data in datas:
        date = data["day"]
        name = data["author"]
        messages = data["message"].strip().lower()
        commit_per_author[name] += 1
        files = data["files"]
        commits_per_day[date] += 1
        
        for word in messages.split():
            word_freq[word] += 1

        for file in files:
            file_per_author[name].add(file)
            unique_file.add(file)

    top_author = max(commit_per_author, key=commit_per_author.get)
    busiest_day = max(commits_per_day, key=commits_per_day.get)
    result = {
        "commits_per_author": dict(commit_per_author),
        "files_per_author": dict(file_per_author),
        "commits_per_day": dict(commits_per_day),
        "word_freq": dict(word_freq),
        "top_author": top_author,
        "busiest_day": busiest_day,
        "total_commits": len(datas),
        "unique_files": unique_file,
    }
    yapper(result)

def yapper(result):
    print("="* 44)
    print(f"commit per author: {result.get("commits_per_author")}")
    print(f"files per author: {result.get("files_per_author")}")
    print(f"Commits per day: {result.get("commits_per_day")}")
    print(f"Word frequency: {result.get("word_freq")}")
    print(f"Top Author: {result.get("top_author")}")
    print(f"Busiest Day: {result.get("busiest_day")}")
    print(f"Total Commits: {result.get("total_commits")}")
    print(f"Unique Files: {result.get("unique_files")}")

    
def main():
    info_fetcher(commits)


if __name__ == "__main__":
    main()