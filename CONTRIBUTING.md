# How we use Git

## Branches

| Branch | Purpose | Who changes it |
| --- | --- | --- |
| main | Live, stable | Pull request from develop at the end of a phase |
| develop | Finished work, combined | Pull requests from feature branches |
| feature/short-name | One task | Its owner |
| fix/short-name | One bug | Its owner |
| hotfix/short-name | Urgent bug in live version; starts from main | Merge to main, then into develop |

## First time on your computer

    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"
    git clone REPOSITORY_ADDRESS
    cd trast
    git switch develop

## Every task

    git switch develop
    git pull
    git switch -c feature/short-name
    # work, then check what changed
    git status
    git diff
    git add path/to/file
    git commit -m "Add login form"
    git push -u origin feature/short-name

Open a pull request into **develop**. After approval, choose "Squash and merge" and delete the branch.
Then on your computer:

    git switch develop
    git pull
    git branch -D feature/short-name     # only after the pull request shows Merged

## Staying up to date (at least daily)

    git switch feature/short-name
    git fetch origin
    git merge origin/develop

## Merge conflicts

1. `git status` lists the conflicted files.
2. In each file, edit the part between `<<<<<<<` and `>>>>>>>` and remove those marks. Ask the other author if unsure.
3. `git add the-file`, then `git commit`.

To give up and go back: `git merge --abort`.

## End of a phase

1. Demonstrate the feature on develop.
2. Open a pull request from develop into main. Use **Create a merge commit**, not squash.
3. Tag the release:

       git switch main
       git pull
       git tag -a v0.1.0 -m "Phase 1"
       git push origin v0.1.0

## Rules

- Small pull requests: one task, ideally finished within a few days.
- Commit messages say what changed: "Add route search API", not "updates".
- Nobody approves their own work. Kijuba reviews Deogratius; Deogratius reviews the others.
- Never commit passwords, keys or `.env`. If one is pushed, replace it immediately; deleting the file is not enough.
- Never `git push --force` to main or develop.
