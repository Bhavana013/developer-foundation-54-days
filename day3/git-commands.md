# Day 3 Git Commands

Use these commands from the project folder:

```text
git status
git switch -c day3-git-workflow
git add day3
git commit -m "Add Day 3 work"
git switch -c day3-conflict-side
git switch day3-git-workflow
git merge day3-conflict-side
```

If Git reports a conflict, edit the marked file and remove the conflict markers. Then finish the merge:

```text
git add day3/conflict.txt
git commit -m "Resolve Day 3 merge conflict"
git diff main...day3-git-workflow
git push -u origin day3-git-workflow
```
