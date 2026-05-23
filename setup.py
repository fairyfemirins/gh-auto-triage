#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name="gh-auto-triage",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.0.0",
        "PyGithub>=1.55.0"
    ],
    entry_points={
        "console_scripts": [
            "gh-auto-triage = gh_auto_triage.cli:cli"
        ]
    }
)