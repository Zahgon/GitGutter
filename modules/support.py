"""Support Information module.

The module provides functions to gain information to be included in issues.
It neither contains normal functionality nor is it used by GitGutter.
"""
import os
import subprocess
import textwrap

import sublime
import sublime_plugin

# get absolute path of the package
try:
    PACKAGE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__spec__.origin)))
except (AttributeError, NameError):
    PACKAGE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.isfile(PACKAGE_PATH):
    # Package is a PACKAGE.sublime-package so get its filename
    PACKAGE, _ = os.path.splitext(os.path.basename(PACKAGE_PATH))
elif os.path.isdir(PACKAGE_PATH):
    # Package is a directory, so get its basename
    PACKAGE = os.path.basename(PACKAGE_PATH)
else:
    raise ValueError('Package is no file and no directory!')


def git(*args):
    """Read version of git binary."""
    pass


def git_version():
    """Read version of git binary."""
    pass


def gitgutter_version():
    """Read commit hash or version of GitGutter."""
    pass


def module_version(module, attr):
    """Format the module version."""
    pass


def is_installed_by_package_control():
    """Check if installed by package control."""
    pass


class GitGutterSupportInfoCommand(sublime_plugin.ApplicationCommand):
    """Support Information Command."""

    @staticmethod
    def run():
        """Run command."""
        pass
