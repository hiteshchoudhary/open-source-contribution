# Git Cheat Sheet

A quick reference to commonly used Git commands for managing
repositories, tracking changes, working with branches, synchronizing
with remote repositories, and maintaining project history.

Git is a free and open-source distributed version control system. This
README organizes the commands from the supplied Git Cheat Sheet into
practical sections.

## Table of Contents

-   [Installation and GUIs](#installation-and-guis)
-   [Initial Setup](#initial-setup)
-   [Create or Clone a Repository](#create-or-clone-a-repository)
-   [Stage and Commit Changes](#stage-and-commit-changes)
-   [Branches and Merging](#branches-and-merging)
-   [Inspect and Compare](#inspect-and-compare)
-   [Share and Update](#share-and-update)
-   [Track File and Path Changes](#track-file-and-path-changes)
-   [Ignore Files](#ignore-files)
-   [Rewrite History](#rewrite-history)
-   [Temporary Changes with Stash](#temporary-changes-with-stash)

## Installation and GUIs

GitHub provides graphical tools for working with repositories:

-   **GitHub for Windows:** https://windows.github.com
-   **GitHub for Mac:** https://mac.github.com
-   **Git for all platforms:** http://git-scm.com

For Linux and Solaris, the cheat sheet points to the official Git
website for the latest release.

## Initial Setup

Configure the name and email address associated with your Git history.
These settings apply to all local repositories when `--global` is used.

``` bash
git config --global user.name "First Last"
git config --global user.email "your-email@example.com"
git config --global color.ui auto
```

-   `user.name`: Sets the name shown in version history.
-   `user.email`: Sets the email associated with commits.
-   `color.ui`: Enables automatic command-line coloring.

## Create or Clone a Repository

Initialize a Git repository in the current directory:

``` bash
git init
```

Download an existing repository from a hosted URL:

``` bash
git clone <url>
```

## Stage and Commit Changes

Use these commands to inspect changes, stage files, and create commits.

  ---------------------------------------------------------------------------
  Command                                 Purpose
  --------------------------------------- -----------------------------------
  `git status`                            Show modified files and files
                                          staged for the next commit.

  `git add <file>`                        Stage a file for the next commit.

  `git reset <file>`                      Unstage a file while keeping its
                                          working-directory changes.

  `git diff`                              Show changes that have not been
                                          staged.

  `git diff --staged`                     Show changes that are staged but
                                          not yet committed.

  `git commit -m "descriptive message"`   Commit staged content as a new
                                          snapshot.
  ---------------------------------------------------------------------------

Typical workflow:

``` bash
git status
git add <file>
git diff --staged
git commit -m "Describe your changes"
```

## Branches and Merging

Branches let you isolate work and integrate changes.

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git branch`                        List local branches; `*` marks the
                                      current branch.

  `git branch <branch-name>`          Create a branch at the current
                                      commit.

  `git checkout <branch>`             Switch to another branch.

  `git merge <branch>`                Merge the specified branch into the
                                      current branch.

  `git log`                           Show the current branch's commit
                                      history.
  -----------------------------------------------------------------------

Example:

``` bash
git branch feature-login
git checkout feature-login
# Make and commit changes on this branch.
git checkout main
git merge feature-login
```

## Inspect and Compare

Use these commands to examine commit history, file changes, and Git
objects.

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git log`                           Show commit history for the current
                                      branch.

  `git log branchB..branchA`          Show commits in `branchA` that are
                                      not in `branchB`.

  `git log --follow <file>`           Show commits that changed a file,
                                      including across renames.

  `git diff branchB...branchA`        Show changes in `branchA` that are
                                      not in `branchB`.

  `git show <SHA>`                    Display a Git object in
                                      human-readable format.
  -----------------------------------------------------------------------

## Share and Update

These commands connect your local repository with a remote repository.

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git remote add <alias> <url>`      Add a remote repository URL under
                                      an alias.

  `git fetch <alias>`                 Fetch branches and updates from the
                                      remote.

  `git merge <alias>/<branch>`        Merge a remote branch into the
                                      current branch.

  `git push <alias> <branch>`         Push local branch commits to the
                                      remote branch.

  `git pull`                          Fetch and merge commits from the
                                      tracking remote branch.
  -----------------------------------------------------------------------

Example:

``` bash
git remote add origin <repository-url>
git fetch origin
git push origin main
git pull
```

## Track File and Path Changes

  -------------------------------------------------------------------------
  Command                               Purpose
  ------------------------------------- -----------------------------------
  `git rm <file>`                       Remove a file from the project and
                                        stage the removal.

  `git mv <existing-path> <new-path>`   Move or rename a file and stage the
                                        path change.

  `git log --stat -M`                   Show commit logs with information
                                        about paths that moved.
  -------------------------------------------------------------------------

## Ignore Files

Create a `.gitignore` file to prevent matching files and directories
from being staged unintentionally.

Example `.gitignore` patterns from the cheat sheet:

``` gitignore
logs/
*.notes
pattern*/
```

You can also configure a system-wide ignore file for all local
repositories:

``` bash
git config --global core.excludesfile <file>
```

## Rewrite History

These commands can change commit history and the working tree.

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git rebase <branch>`               Apply commits from the current
                                      branch on top of the specified
                                      branch.

  `git reset --hard <commit>`         Reset the staging area and working
                                      tree to the specified commit.
  -----------------------------------------------------------------------

> **Caution:** `git reset --hard` discards uncommitted changes in the
> working tree. Use it only when you are sure you no longer need those
> changes.

## Temporary Changes with Stash

Stash temporarily stores modified, tracked files so you can switch
branches or work on something else.

  -----------------------------------------------------------------------
  Command                             Purpose
  ----------------------------------- -----------------------------------
  `git stash`                         Save modified and staged changes.

  `git stash list`                    List stashed changes in stack
                                      order.

  `git stash pop`                     Reapply the most recent stash and
                                      remove it from the stash list.

  `git stash drop`                    Discard the most recent stash.
  -----------------------------------------------------------------------

Example:

``` bash
git stash
git stash list
git stash pop
```

## Quick Reference: Common Workflow

``` bash
# Check the current state
git status

# Stage changes
git add .

# Review staged changes
git diff --staged

# Commit changes
git commit -m "Your commit message"

# Push commits to the remote repository
git push origin main
```

------------------------------------------------------------------------
