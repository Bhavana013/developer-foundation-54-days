# Git Commands – Day 3

## 1. Git Setup

```bash
git --version - Checks the installed Git version. 
git config --global user.name "Your Name" - Sets your name for Git commits.
git config --global user.email "your-email@example.com" -	Sets your email for Git commits.
```

## 2. Git Initialization

```bash
git init - 	Initializes a new Git repository in the current folder.
git status - 	Shows modified, staged, and untracked files.
```

## 3. Branch Commands

```bash
git branch - 	Displays all local branches.
git branch feature-profile - Creates a new branch named feature-profile.
git switch feature-profile - 	Switches to the feature-profile branch.
git switch -c feature-login - Creates and switches to a new feature-login branch.
git switch main - Switches back to the main branch.
```

## 4. Staging and Commit

```bash
git add README.md - 	Stages the README.md file for committing.
git add . - 	Stages all changes in the current directory and its subdirectories.
git commit -m "Add project documentation" - 	Saves staged changes with a descriptive message.
``` 

## 5. Commit History

```bash
git log - 	Displays the detailed commit history.
git log --oneline - 	Displays commit history in a short, one-line format.
```

## 6. Merge Commands

```bash
git switch main - 	Switches to the main branch before merging.
git merge feature-profile - Merges changes from feature-profile into the current branch.
```

## 7. Remote Repository

```bash
git remote -v - 	Displays connected remote repository URLs.
git remote add origin YOUR_GITHUB_REPOSITORY_URL - Connects your local repository to a GitHub repository named origin.
git push -u origin main - 	Pushes the main branch to GitHub and sets its upstream.
git push -u origin feature-profile - Pushes the feature-profile branch to GitHub and sets its upstream
git pull origin main - Fetches and integrates changes from GitHub's main branch..

## 8. Difference Commands

```bash
git diff - 	Shows unstaged changes in your files.
git diff --staged - Shows changes that are staged for committing
git diff main..feature-profile - Shows differences between the main and feature-profile branches.
```

## 9. Useful Commands

```bash
git branch -d feature-profile - Deletes the feature-profile branch if it has been merged.
git status - 	Checks the current working tree status.
git restore filename - 	Discards unstaged changes in the specified file.
```

## Important

- add = stage changes
- commit = save changes in Git history
- push = upload commits to GitHub
- pull = fetch and integrate remote changes
- merge = combine branch changes
- diff = compare changes