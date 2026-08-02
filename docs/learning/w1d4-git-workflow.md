# W1D4: Git Workflow

## Standard feature workflow

1. Switch to the main branch.
2. Update the main branch.
3. Create a feature branch.
4. Make one focused change.
5. Review the change.
6. Stage the required files.
7. Commit with a meaningful message.
8. Merge the completed branch into main.

## Useful commands

```bash
git status
git diff
git add <file>
git diff --staged
git commit -m "docs: add Git workflow notes"
git log --oneline --decorate --graph --all



```

## Commit message structure

```text
<type>: <short description>
```

Common types:

- `feat`: new functionality
- `fix`: bug correction
- `docs`: documentation
- `test`: tests
- `refactor`: code restructuring
- `chore`: maintenance work

Temporary sentence for revert practice.
