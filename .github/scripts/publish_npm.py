"""Publish the package in the current directory to npm from its release tag."""

import json
import os
import subprocess
import sys


def npm(*args):
    return subprocess.run(["npm", *args], check=True, text=True, stdout=subprocess.PIPE).stdout.strip()


def dist_tag(version, latest):
    key = lambda v: tuple(int(part) for part in v.split("."))
    if key(version) > key(latest):
        return "latest"
    # An older release line must not take over "latest".
    return "line-" + version.rsplit(".", 1)[0]


def main():
    with open("package.json", encoding="utf-8") as f:
        package = json.load(f)
    name, version = package["name"], package["version"]
    ref = os.environ["GITHUB_REF_NAME"]
    if ref != f"v{version}":
        sys.exit(f"tag {ref} does not match package.json version {version}")
    if version in json.loads(npm("view", name, "versions", "--json")):
        print(f"{name}@{version} is already published")
        return
    tag = dist_tag(version, npm("view", name, "dist-tags.latest"))
    # npm rejects OIDC publishing unless repository.url names this repository.
    url = f"git+https://github.com/{os.environ['GITHUB_REPOSITORY']}.git"
    npm("pkg", "set", "repository.type=git", f"repository.url={url}")
    print(npm("publish", "--tag", tag))


if __name__ == "__main__":
    main()
