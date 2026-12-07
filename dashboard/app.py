
import json

import requests
import streamlit as st

from repocare.analyzer import analyze_repository
from repocare.assistants import (
    draft_release_notes,
    pull_request_checklist,
    suggest_issue_labels,
)
from repocare.github_client import GitHubClient, parse_repo


st.set_page_config(page_title="RepoCare AI", page_icon="🛠️", layout="wide")
st.title("🛠️ RepoCare AI")
st.caption("Free, human-in-the-loop repository maintenance assistant.")

local_tab, github_tab, helper_tab = st.tabs(
    ["Local analysis", "GitHub overview", "Maintainer helpers"]
)

with local_tab:
    folder = st.text_input("Repository folder", ".")
    if st.button("Analyze folder"):
        try:
            report = analyze_repository(folder)
            st.metric("Checklist score", f"{report['score']}%")
            st.progress(report["score"] / 100)
            st.caption(report["score_note"])
            st.dataframe(report["checks"], use_container_width=True)
            st.download_button(
                "Download JSON",
                json.dumps(report, indent=2),
                file_name="repocare-report.json",
            )
        except ValueError as error:
            st.error(str(error))

with github_tab:
    repo_input = st.text_input("GitHub repository (owner/repo or URL)")
    if st.button("Fetch public repository"):
        try:
            owner, repo = parse_repo(repo_input)
            client = GitHubClient()
            info = client.repository(owner, repo)

            st.subheader(info["full_name"])
            st.write(info.get("description") or "No description.")

            a, b, c = st.columns(3)
            a.metric("Stars", info.get("stargazers_count", 0))
            b.metric("Forks", info.get("forks_count", 0))
            c.metric("Open issues", info.get("open_issues_count", 0))

            st.markdown(f"[Open on GitHub]({info['html_url']})")

            for issue in client.issues(owner, repo):
                st.markdown(
                    f"- [#{issue['number']} — {issue['title']}]"
                    f"({issue['html_url']})"
                )
        except (ValueError, requests.RequestException) as error:
            st.error(f"GitHub request failed: {error}")

with helper_tab:
    title = st.text_input("Issue title")
    body = st.text_area("Issue description")

    if st.button("Suggest issue labels"):
        st.write(suggest_issue_labels(title, body))

    pr_title = st.text_input("PR title")
    pr_body = st.text_area("PR description")

    if st.button("Create PR checklist"):
        for item in pull_request_checklist(pr_title, pr_body):
            st.write(f"- [ ] {item}")

    version = st.text_input("Release version", "0.1.0")
    merged = st.text_area("Merged PR titles (one per line)")

    if st.button("Draft release notes"):
        st.code(
            draft_release_notes(version, merged.splitlines()),
            language="markdown",
        )

st.sidebar.info("Rule-based first release. GitHub integration is read-only.")

    if st.button("Draft release notes"):
        st.code(draft_release_notes(version, merged.splitlines()), language="markdown")

st.sidebar.info("Rule-based first release. GitHub integration is read-only.")
