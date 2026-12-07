
import argparse
import json
import sys

import requests

from repocare.analyzer import analyze_repository
from repocare.github_client import GitHubClient, parse_repo


def main(argv=None):
    parser = argparse.ArgumentParser(prog="repocare")
    commands = parser.add_subparsers(dest="command", required=True)

    analyze = commands.add_parser("analyze")
    analyze.add_argument("path")
    analyze.add_argument("--json-out")

    github = commands.add_parser("github")
    github.add_argument("repository")

    args = parser.parse_args(argv)

    try:
        if args.command == "analyze":
            report = analyze_repository(args.path)

            print(
                f"Repository health: "
                f"{report['score']}% ({report['passed']}/{report['total']})"
            )

            for item in report["checks"]:
                status = "PASS" if item["passed"] else "TODO"
                print(f"[{status}] {item['label']}")

                if item["recommendation"]:
                    print(f"  {item['recommendation']}")

            print(report["score_note"])

            if args.json_out:
                with open(args.json_out, "w", encoding="utf-8") as stream:
                    json.dump(report, stream, indent=2)

                print(f"Report saved: {args.json_out}")

        else:
            owner, repo = parse_repo(args.repository)
            client = GitHubClient()
            info = client.repository(owner, repo)

            print(
                f"{info['full_name']} — "
                f"{info.get('description') or 'No description'}"
            )

            print(
                f"Stars: {info.get('stargazers_count', 0)} | "
                f"Open issues: {info.get('open_issues_count', 0)}"
            )

            for issue in client.issues(owner, repo):
                print(f"- #{issue['number']} {issue['title']}")

    except (
        OSError,
        ValueError,
        requests.RequestException,
    ) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

if __name__ == "__main__":
    raise SystemExit(main())
