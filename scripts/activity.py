"""Collect only aggregate numbers. Use a public, unauthenticated snapshot locally."""
import json
import os
import re
from collections import Counter
from datetime import date, timedelta
from urllib.request import Request, urlopen

USER = "talestfpn"
API = "https://api.github.com"


def fetch(url, query=None, token=None):
    headers = {"User-Agent": "talestfpn-profile"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = json.dumps(query).encode() if query else None
    with urlopen(Request(url, data, headers), timeout=30) as response:
        return response.read().decode()


def public_days(html):
    cells = dict(re.findall(r'<td\b[^>]*data-date="([\d-]+)"[^>]*id="([^"]+)"', html))
    tips = dict(re.findall(r'<tool-tip\b[^>]*for="([^"]+)"[^>]*>(No|[\d,]+) contributions? on', html))
    return {day: int(tips[key].replace(",", "")) if tips[key] != "No" else 0
            for day, key in cells.items()}


def public_snapshot():
    repos, languages = [], Counter()
    page = 1
    while True:
        batch = json.loads(fetch(f"{API}/users/{USER}/repos?per_page=100&page={page}"))
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    for repo in repos:
        if not repo["fork"] and repo["size"]:
            languages.update(json.loads(fetch(repo["languages_url"])))
    days = public_days(fetch(f"https://github.com/users/{USER}/contributions"))
    return len(repos), sum(r["stargazers_count"] for r in repos), languages, days, False


QUERY = """
query($login:String!, $after:String) {
  viewer { login }
  user(login:$login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
    repositories(first:100,after:$after,ownerAffiliations:[OWNER]) {
      pageInfo { hasNextPage endCursor }
      nodes {
        isPrivate isFork stargazerCount
        languages(first:100,orderBy:{field:SIZE,direction:DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


def graphql_snapshot(token, personal):
    languages, days = Counter(), {}
    cursor = None
    count = stars = 0
    private = False
    while True:
        payload = {"query": QUERY, "variables": {"login": USER, "after": cursor}}
        result = json.loads(fetch(API + "/graphql", payload, token))
        if result.get("errors") or not result.get("data"):
            raise RuntimeError("GitHub GraphQL indisponível. Verifique as permissões.")
        data = result["data"]
        if personal and data["viewer"]["login"].lower() != USER:
            raise ValueError("PROFILE_TOKEN pertence a outra conta.")
        user = data["user"]
        if not days:
            weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
            days = {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}
        repos = user["repositories"]
        for repo in repos["nodes"]:
            count += 1
            stars += repo["stargazerCount"]
            private |= repo["isPrivate"]
            if not repo["isFork"]:
                for edge in repo["languages"]["edges"]:
                    languages[edge["node"]["name"]] += edge["size"]
        if not repos["pageInfo"]["hasNextPage"]:
            break
        cursor = repos["pageInfo"]["endCursor"]
    return count, stars, languages, days, private


def snapshot():
    token = os.getenv("PROFILE_TOKEN")
    access = token or os.getenv("PROFILE_GITHUB_TOKEN")
    result = graphql_snapshot(access, bool(token)) if access else public_snapshot()
    count, stars, languages, days, private = result
    if not count or not languages or len(days) < 365:
        raise ValueError("Dados incompletos. Mantendo a última versão.")
    end = date.fromisoformat(max(days))
    calendar = [(end - timedelta(days=i), days[(end - timedelta(days=i)).isoformat()])
                for i in reversed(range(365))]
    return count, stars, languages, calendar, private
