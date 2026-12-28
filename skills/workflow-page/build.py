#!/usr/bin/env python3
"""Builds one repo's workflow page: Work management and PR review.

Usage: python3 -I build.py <workflow folder> <prs.json> <repo name> <out index.html> [linear.json]

- <workflow folder>: the repo's workflow folder (specs/, specs/closed/, reviews/).
- <prs.json>: the repo's PRs from `gh api repos/<owner>/<repo>/pulls?state=all&per_page=100`,
  reduced to number, title, state, merged, head, base, url.
- [linear.json]: optional list of tickets {id, title, status, url, parent, blocked_by:[...]}.
"""
import json, os, re, sys, glob, datetime

ID = r"\b(?:[A-Z][A-Z0-9]*|[a-z][a-z0-9]*)-\d+\b"  # ABC-12, TASK-1 or task-1


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def field(md, name):
    m = re.search(r"\*\*" + re.escape(name) + r":\*\*\s*([^\n·]*)", md)
    return m.group(1).strip() if m else ""


def ids_in(text):
    return re.findall(ID, text or "")


def parse_spec(path, closed):
    name = os.path.basename(path)[:-3]
    m = re.match(r"(" + ID + r") - (.+?)(?: - (v\d+))?$", name)
    if not m:
        return None
    md = read(path)
    sid, title, ver = m.group(1), m.group(2), m.group(3) or "v1"
    if title.endswith(("build report", "PR review spec")) or " - PR review spec - round " in name:
        return None  # reports and review specs are not tickets
    kind = "plan" if title.endswith(" - plan") else "spec"
    if kind == "plan":
        title = title[: -len(" - plan")]
    status = field(md, "Status") or ("Closed" if closed else "Draft")
    blocked = field(md, "Blocked by")
    return {"id": sid, "title": title, "version": ver, "kind": kind, "status": status,
            "blocked_by": [] if blocked.lower().startswith("none") else ids_in(blocked),
            "agent": field(md, "Agent"), "file": name + ".md", "closed": closed, "md": md}


def action_list(plan):
    """Rows of the plan's action list: | id | ticket | after | blocked by | size |."""
    rows = []
    for line in plan["md"].splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(ID, cells[0]):
            rows.append({"id": cells[0], "title": cells[1], "after": cells[2],
                         "blocked_by": [] if cells[3].lower().startswith("none") else ids_in(cells[3]),
                         "size": cells[4] if len(cells) > 4 else "", "parent": plan["id"],
                         "optional": False})
    # rows after an "Optional" line are optional
    md = plan["md"]
    k = md.find("Optional")
    if k > -1:
        tail = md[k:]
        for r in rows:
            if re.search(r"\|\s*" + re.escape(r["id"]) + r"\s*\|", tail):
                r["optional"] = True
    return rows


def inline_images(md, base):
    """The page can only show data: images, so local PNG, JPEG and WebP files are embedded."""
    import base64
    def sub(m):
        path = os.path.normpath(os.path.join(base, m.group(2)))
        ext = os.path.splitext(path)[1].lower().lstrip(".")
        if ext in ("png", "jpg", "jpeg", "webp") and os.path.isfile(path) and os.path.getsize(path) < 2_000_000:
            mime = "jpeg" if ext == "jpg" else ext
            return "![%s](data:image/%s;base64,%s)" % (m.group(1), mime, base64.b64encode(open(path, "rb").read()).decode())
        return m.group(0)
    return re.sub(r"!\[([^\]]*)\]\((?!https?:|data:)([^)\s]+)\)", sub, md)


REVIEW_STATES = {
    "waiting for your notes": "Waiting for you",
    "drafts waiting for your approval": "Drafts to approve",
    "comments posted": "Comments posted",
    "waiting for fixes": "Building fixes",
    "fixes pushed": "Re-review",
    "re-review": "Re-review",
    "in review": "In review",
    "done": "Ready to merge",
}


IMG = (".png", ".jpg", ".jpeg", ".webp")


def add_screenshots(md, d, n):
    """Shows the round's images in its Screenshots section, even when the review only names the files.

    Looks in reviews/<id>/review-v<n>/, then the builder's reviews/<id>/screenshots/, then reviews/<id>/."""
    for folder in ("review-v%d" % n, "screenshots", ""):
        files = sorted(f for f in glob.glob(os.path.join(d, folder, "*")) if f.lower().endswith(IMG))
        if files:
            break
    if not files:
        return md
    extra = "".join("\n\n**%s**\n\n![%s](%s)" % (os.path.basename(f), os.path.basename(f), os.path.relpath(f, d))
                    for f in files if "](" + os.path.relpath(f, d) + ")" not in md and "](" + os.path.basename(f) + ")" not in md)
    if not extra:
        return md
    m = re.search(r"^## Screenshots[^\n]*\n", md, re.M)
    if not m:
        return md.rstrip() + "\n\n## Screenshots\n" + extra + "\n"
    nxt = re.search(r"^## ", md[m.end():], re.M)
    k = m.end() + (nxt.start() if nxt else len(md) - m.end())
    return md[:k].rstrip() + extra + "\n\n" + md[k:]


def find_pr(tid, prs):
    t = tid.lower()
    for p in prs:
        if p["head"].lower().startswith(t + "/") or ("[" + t + "]") in p["title"].lower():
            return p
    return None


def pr_state(p):
    if not p:
        return ""
    return "merged" if p.get("merged") else p["state"]


def build(folder, prs, linear):
    specs = []
    for closed, pat in ((False, "specs/*.md"), (True, "specs/closed/*.md")):
        for p in sorted(glob.glob(os.path.join(folder, pat))):
            s = parse_spec(p, closed)
            if s:
                specs.append(s)
    plans = [s for s in specs if s["kind"] == "plan" and not s["closed"]]
    tickets = {}
    for t in linear:
        tickets[t["id"]] = dict(t, source="Linear", spec=None)
    for pl in plans:
        for r in action_list(pl):
            t = tickets.setdefault(r["id"], {"id": r["id"], "source": "Plan"})
            for k in ("title", "after", "size", "parent", "optional"):
                t.setdefault(k, r[k])
            t.setdefault("blocked_by", r["blocked_by"])
            t.setdefault("status", "Planned")
            t["plan_status"] = pl["status"]
    for s in specs:
        if s["kind"] != "spec":
            continue
        t = tickets.setdefault(s["id"], {"id": s["id"], "title": s["title"], "source": "Spec"})
        cur = t.get("spec")
        if not cur or (not s["closed"] and cur.get("closed")) or s["version"] > cur.get("version", ""):
            t["spec"] = {"file": s["file"], "status": s["status"], "version": s["version"], "closed": s["closed"], "md": s["md"]}
            t["status"] = s["status"]
            if s["blocked_by"]:
                t["blocked_by"] = s["blocked_by"]
    for t in tickets.values():
        t.setdefault("blocked_by", [])
        p = find_pr(t["id"], prs)
        t["pr"] = {"number": p["number"], "url": p["url"], "state": pr_state(p), "head": p["head"]} if p else None
        if t["pr"] and t["pr"]["state"] == "merged":
            t["status"] = "Merged"
    for t in tickets.values():
        waits = []
        for b in t["blocked_by"]:
            bt = tickets.get(b)
            st = (bt or {}).get("pr") or {}
            if not bt or st.get("state") != "merged":
                waits.append({"id": b, "pr_open": st.get("state") == "open"})
        t["waits_on"] = [w["id"] for w in waits]
        stackable = bool(waits) and all(w["pr_open"] for w in waits)  # git-safety rule 2: build on top of open blocker PRs
        if t["status"] == "Approved" and not t["pr"] and (not waits or stackable):
            t["ready"] = "Ready (stack)" if stackable else "Ready"
        else:
            t["ready"] = ""
    order = sorted(tickets.values(), key=lambda t: (t.get("parent") or t["id"], int(t["id"].split("-")[1])))
    reviews = []
    for d in sorted(glob.glob(os.path.join(folder, "reviews", "*")), key=lambda d: (len(os.path.basename(d)), os.path.basename(d))):
        if not os.path.isdir(d):
            continue
        rid = os.path.basename(d)
        rounds = sorted(glob.glob(os.path.join(d, "review-v*.md")), key=lambda p: int(re.search(r"v(\d+)", p).group(1)))
        opt = lambda n: read(os.path.join(d, n)) if os.path.exists(os.path.join(d, n)) else ""
        log = opt("log.md")
        spec_md = opt(rid + " - PR review spec.md")
        if not rounds and not spec_md:
            continue
        latest = inline_images(add_screenshots(read(rounds[-1]), d, len(rounds)), d) if rounds else ""
        t = tickets.get(rid, {})
        p = find_pr(rid, prs)
        prst = pr_state(p)
        done = "Review status: done" in log
        # The Status line holds one fixed state; anything after it (" (...)", " - ...") is detail for the main content.
        status = re.split(r" \(| - | — ", field(latest, "Status"))[0].strip()
        if prst in ("merged", "closed") or (done and not p):
            state = "Merged" if prst == "merged" else "Closed"
        elif done:
            state = "Ready to merge"
        elif not rounds:
            state = "Building" if t.get("status") == "Building" else "Waiting for review"
        else:
            state = REVIEW_STATES.get(status.lower(), status or "In review")
        m = re.search(r"^# (.+)$", latest or spec_md, re.M)
        reviews.append({"id": rid, "title": t.get("title") or (m.group(1) if m else rid), "latest": latest,
                        "round": len(rounds), "earlier": [os.path.basename(r) for r in rounds[:-1]],
                        "issues": opt("issues.md"), "log": log, "spec": spec_md, "status": status,
                        "state": state, "closed": state in ("Merged", "Closed"), "done": done,
                        "pr": {"number": p["number"], "url": p["url"], "state": prst} if p else None})
    pls = [{"id": p["id"], "title": p["title"], "status": p["status"], "file": p["file"], "md": p["md"]} for p in plans]
    return {"tickets": order, "plans": pls, "reviews": reviews,
            "prs": [{"number": p["number"], "title": p["title"], "url": p["url"], "state": pr_state(p), "head": p["head"]} for p in prs]}


COLUMNS = ["ID", "Issue", "From", "Decision", "State"]
FROM = {"pr-reviewer", "notes", "other comments"}
DECISION = {"waiting decision", "fix in this pr", "closed"}
STATE = re.compile(r"reviewing|waiting review from \S.*|wait decision from \S.*|drafting comments|fixing comments|re-reviewing|ready to merge|closed")


PARTS = ["Description", "What is happening in the code", "The fix", "Draft comment"]
CONTEXT = ["Context you need before reading", "What this PR does", "How the new flow works"]
LEARNINGS = ["Topics in this PR", "Topics explained", "Lessons from the review"]
TOPICS_HEADER = "| # | Topic | Kind | Where | Learn first |\n|---|---|---|---|---|\n"


def section(md, title):
    """The text of one ## section, without its heading."""
    m = re.search(r"^## " + re.escape(title) + r"[^\n]*\n(.*?)(?=^## |\Z)", md, re.M | re.S)
    return m.group(1) if m else ""


def check_details(review):
    """Lists what breaks the issue details and Context format (review-pr/reference.md)."""
    if not review["latest"]:
        return []
    out, blocks = [], {}
    for block in re.split(r"^(?=### )", section(review["latest"], "Issues"), flags=re.M)[1:]:
        m = re.match(r"### ([FQ]\d+): ", block)
        if m:
            blocks[m.group(1)] = block
        else:
            out.append("not an issue, move it to Other: " + block.splitlines()[0])
    for iid in re.findall(r"^\| ([A-Z]\d+) \|", review["issues"], re.M):
        if iid not in blocks:
            out.append("%s: no details in the latest round" % iid)
            continue
        missing = [f for f in ("File", "Effort", "Blocker") if "**%s:**" % f not in blocks[iid]]
        missing += [p for p in PARTS if "\n#### %s\n" % p not in blocks[iid]]
        if missing:
            out.append("%s: missing %s" % (iid, ", ".join(missing)))
    if re.findall(r"^### (.+?)\s*$", section(review["latest"], "Context"), re.M)[:3] != CONTEXT:
        out.append("Context must start with: " + ", ".join(CONTEXT))
    return out + check_learnings(section(review["latest"], "Learnings"))


def check_learnings(md):
    """Lists what breaks the Learnings format (review-pr/reference.md, "The Learnings tab")."""
    if re.findall(r"^### (.+?)\s*$", md, re.M) != LEARNINGS:
        return ["Learnings must have: " + ", ".join(LEARNINGS)]
    out = [] if TOPICS_HEADER in md else ["Learnings: the topics table must start with: " + TOPICS_HEADER]
    listed = re.findall(r"^\| (\d+) \| (.+?) \|", md, re.M)
    explained = re.findall(r"^#### (\d+)\. (.+?)\s*$", md, re.M)
    out += ["Learnings: topic %s has no explanation: %s" % t for t in listed if t not in explained]
    out += ["Learnings: topic %s is not in the table: %s" % t for t in explained if t not in listed]
    return out or ([] if listed else ["Learnings: no topics"])


def check_issues(review):
    """Lists what breaks the issues table format (review-pr/reference.md, "The issues table")."""
    cells = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    rows = [cells(l) for l in review["issues"].splitlines() if l.startswith("|")]
    if not rows:
        return []
    if rows[0] != COLUMNS:
        return ["the columns must be " + ", ".join(COLUMNS)]
    heads = dict(re.findall(r"^### ([FQ]\d+): (.+?)\s*$", review["latest"], re.M))
    out = []
    for r in rows[2:]:
        if len(r) != len(COLUMNS):
            out.append("%s: %d cells, not %d" % (r[0], len(r), len(COLUMNS)))
            continue
        iid, name, source, decision, state = r
        if not re.fullmatch(r"[FQ]\d+", iid):
            out.append("%s: the id must be F or Q and a number" % iid)
        if iid in heads and heads[iid] != name:
            out.append("%s: the name is not the same as its heading: %r, %r" % (iid, name, heads[iid]))
        if source not in FROM:
            out.append("%s: From %r" % (iid, source))
        if decision not in DECISION:
            out.append("%s: Decision %r" % (iid, decision))
        if not STATE.fullmatch(state):
            out.append("%s: State %r" % (iid, state))
    return out


PAGE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "template.html"), encoding="utf-8").read()


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__.strip())
    folder, prs_path, repo, out = sys.argv[1:5]
    linear = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else []
    data = build(folder, json.load(open(prs_path)), linear)
    data["repo"] = repo
    data["built"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    blob = json.dumps(data).replace("</", "<\\/")
    html = PAGE.replace("{{REPO}}", repo.replace("<", "&lt;")).replace("/*DATA*/null", blob)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    for r in data["reviews"]:
        if not r["closed"]:
            for problem in check_issues(r) + check_details(r):
                print("CHECK", r["id"], problem)
    print(out, len(data["tickets"]), "tickets", len(data["reviews"]), "reviews")


if __name__ == "__main__":
    main()
