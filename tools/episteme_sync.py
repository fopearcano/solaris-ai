#!/usr/bin/env python3
"""Synchronize one EPISTEME step. Only a tested integration PR can move develop."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = "fopearcano/solaris-ai"
BRANCH = {
    "01": "feature/runtime", "02": "feature/engine", "J1": "integration/j1",
    "03": "feature/runtime", "04": "feature/runtime", "05": "feature/runtime",
    "06": "feature/inspector", "J2": "integration/j2",
    "07": "feature/laboratory", "08": "feature/archive", "J3": "integration/j3",
    "09": "feature/feedback", "10": "feature/feedback",
    "11": "integration/candidate", "12": "develop",
}
INPUTS = {"J1": ("01", "02"), "J2": ("05", "06"), "J3": ("07", "08"), "11": ("10",)}
# A new wave starts only after the preceding integration reached develop.
AFTER = {"03": "J1", "04": "J1", "05": "J1", "06": "J1", "J2": "J1",
         "07": "J2", "08": "J2", "J3": "J2", "09": "J3", "10": "J3",
         "11": "J3", "12": "11"}


def run(*cmd):
    return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, text=True).stdout.strip()


def git(*args):
    return run("git", *args)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def verify_origin():
    urls = {prefix + REPO + end for prefix in
            ("https://github.com/", "git@github.com:", "ssh://git@github.com/")
            for end in ("", ".git")}
    for options in ([], ["--push"]):
        lines = git("remote", "get-url", *options, "--all", "origin").splitlines()
        require(len(lines) == 1 and lines[0].rstrip("/") in urls,
                "Verify origin fetch and push URLs. Expected github.com/" + REPO)
    require(not git("status", "--porcelain"), "Use a clean worktree. Preserve existing edits.")
    for name in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-apply", "rebase-merge"):
        require(not Path(git("rev-parse", "--git-path", name)).exists(),
                "Finish the in-progress Git operation before synchronizing.")


def ref(name):
    return "refs/remotes/origin/" + name


def rev(name):
    return git("rev-parse", "--verify", name + "^{commit}")


def ancestor(a, b):
    rc = subprocess.run(["git", "merge-base", "--is-ancestor", a, b]).returncode
    require(rc in (0, 1), "Could not check ancestry.")
    return rc == 0


def fetch(step):
    names = {"develop", BRANCH[step], *(BRANCH[s] for s in INPUTS.get(step, ()))}
    if step in AFTER:
        names.add(BRANCH[AFTER[step]])
    git("fetch", "--no-tags", "origin",
        *("refs/heads/" + n + ":" + ref(n) for n in sorted(names)))
    heads = {n: rev(ref(n)) for n in sorted(names)}
    if step in AFTER:
        previous = heads[BRANCH[AFTER[step]]]
        require(ancestor(previous, heads["develop"]), "Previous integration has not landed.")
        # An untouched seed points at the initial setup, not a completed round.
        require(git("ls-tree", "--name-only", previous, "docs/episteme/acceptance.md"),
                "No earlier acceptance log on the preceding integration branch.")
    return heads


def input_tips(step, heads):
    for other in INPUTS.get(step, ()):
        name = BRANCH[other]
        tip = heads[name]
        require(ancestor(heads["develop"], tip) and tip != heads["develop"],
                name + " needs tested work on the current develop base.")
        require(not git("diff", "--name-only", heads["develop"], tip, "--",
                        ".github/workflows", "tools/episteme_sync.py"),
                name + " changes automation. Stop and review separately.")
        yield name, tip


def prepare(step, heads):
    branch = BRANCH[step]
    tips = list(input_tips(step, heads))
    base, remote = heads["develop"], heads[branch]
    require(ancestor(base, remote) or ancestor(remote, base),
            "Diverged branch. Inspect the history before resuming.")
    exists = git("branch", "--list", branch)
    if exists:
        current = rev("refs/heads/" + branch)
        require(ancestor(current, remote) or ancestor(remote, current), "Local and remote diverged.")
        require(ancestor(current, base) or ancestor(base, current), "Local history diverged.")
        require(ancestor(current, remote), "Unpublished commits exist. Review before resuming.")
        git("switch", branch)
    else:
        git("switch", "--create", branch, "--track", "origin/" + branch)
    git("merge", "--ff-only", remote)
    git("merge", "--ff-only", base)
    for name, tip in tips:
        print("Combining", name, tip, flush=True)
        if not ancestor(tip, "HEAD"):
            git("merge", "--no-ff", "--no-edit", "-m", f"Integrate {name} for {step}", tip)
    print("Working branch", branch, rev("HEAD"))


def publish(step, heads):
    branch = BRANCH[step]
    require(branch.startswith(("feature/", "integration/")), "Audit is read-only.")
    require(git("branch", "--show-current") == branch, "Wrong branch for this step.")
    tip = rev("HEAD")
    require(ancestor(heads["develop"], tip) and tip != heads["develop"],
            "No new candidate on the current develop base.")
    require(ancestor(heads[branch], tip), "Remote advanced. Reconcile and retest.")
    for name, source in input_tips(step, heads):
        require(ancestor(source, tip), name + " changed. Reassemble and retest.")
    git("diff", "--check", heads["develop"], tip)
    require(not git("diff", "--name-only", heads["develop"], tip, "--",
                    ".github/workflows", "tools/episteme_sync.py"),
            "Task commits must not alter automation.")
    own = []
    if step in INPUTS:
        run("gh", "auth", "status", "--hostname", "github.com")
        prs = json.loads(run("gh", "pr", "list", "--repo", REPO, "--head", branch,
                             "--state", "open", "--json", "url,baseRefName,isCrossRepository,isDraft"))
        own = [p for p in prs if not p["isCrossRepository"]]
        if own:
            require(len(own) == 1 and own[0]["baseRefName"] == "develop" and not own[0]["isDraft"],
                    "Unexpected open PR. Check the target and draft state.")
    # Explicit, non-forcing refspec. There is no user-supplied push destination.
    git("push", "origin", tip + ":refs/heads/" + branch)
    require(git("ls-remote", "--refs", "origin", "refs/heads/" + branch).split()[0] == tip,
            "Remote SHA changed. Recheck before continuing.")
    print("Published", branch, tip, flush=True)
    if step not in INPUTS:
        return
    if own:
        print(own[0]["url"])
    else:
        print(run("gh", "pr", "create", "--repo", REPO, "--base", "develop", "--head", branch,
                  "--title", f"EPISTEME {step} — verified integration",
                  "--body", f"Candidate {tip} on {heads['develop']}. See docs/episteme/acceptance.md for checks."))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "publish", "status"))
    parser.add_argument("step", choices=tuple(BRANCH))
    args = parser.parse_args()
    require(Path("tools/episteme_sync.py").is_file(), "Run from the Solaris repository root.")
    verify_origin()
    heads = fetch(args.step)
    for name, sha in heads.items():
        print(name, sha)
    if args.action == "prepare":
        prepare(args.step, heads)
    elif args.action == "publish":
        publish(args.step, heads)
    else:
        tip = heads[BRANCH[args.step]]
        print("Reachable from develop:", ancestor(tip, heads["develop"]))


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError, OSError) as exc:
        sys.exit(f"Sync stopped: {exc}")
