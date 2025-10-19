# Project Flow Documentation

This document defines the branching model, commit conventions, and merge workflow for the Easy Algorithm Backend.
The goal is to maintain modularity, consistency, and traceability across contributions.

---

## Branching Strategy

The repository uses a branch-based workflow to isolate development work, ensure reviews before merges, and maintain a stable release branch.

### Branch Types

- **`main`**  
  - Contains the latest stable release code.
  - Only merged after review and passing tests.
  - No direct commits allowed.

- **`develop`**  
  - Tracks ongoing development work.
  - Feature branches are merged here after approval.
  - Regularly rebased from `main` to keep it up-to-date.

- **`feature/{feature-name}`**  
  - Used for working on individual features.
  - Branch naming convention: `feature/login-ui` or `feature/integration-x-api`.

- **`bugfix/{issue-number}-{description}`**  
  - Dedicated for bug fixes.
  - Example: `bugfix/42-login-issue`.

- **`release/{version}`**  
  - Tracks release preparation (e.g., `release/1.0.0`).
  - Bug fixes and last-minute adjustments merged here.

- **`hotfix/{issue-number}-{description}`**  
  - Used for critical, time-sensitive patches to the `main` branch.
  - Example: `hotfix/99-crash-on-launch`.

---

### Difference Between `develop` and `main`

The **`develop`** and **`main`** branches serve distinct roles in the project:

- **`main` Branch:**  
  - **Purpose:** Holds the latest **stable, production-ready code**.  
  - **Usage:** Reflects the **live version** of the project. Only tested changes are merged here, typically via release branches or hotfixes. Direct commits are not allowed.

- **`develop` Branch:**  
  - **Purpose:** Acts as the **integration branch** for new features and fixes.  
  - **Usage:** Aggregates work from feature branches and may contain unstable code. Code is tested here before being merged into `main`.

### Key Differences

| Aspect                | `main`                                  | `develop`                                 |
|-----------------------|-----------------------------------------|-------------------------------------------|
| **Purpose**           | Production-ready code                   | Ongoing development and integration       |
| **Stability**         | Always stable and deployable            | May contain unstable or incomplete code   |
| **Direct Commits**    | Not allowed (except hotfixes)           | Allowed but discouraged                   |

This strategy helps maintain a **stable production environment** while allowing flexibility for development.

---

## Commit Message Conventions

Consistent commit messages improve readability, history tracking, and versioning.

### Format

```
<type>(<scope>): <subject>

<body>  # optional
<footer>  # optional
```

### Examples

- `feat(algorithm): add AVL tree insert logic`
- `fix(emitter): correct delay handling during emit`
- `docs(registry): clarify event mapping structure`

### Commit Types
- **feat:** A new feature
- **fix:** A bug fix
- **docs:** Documentation changes only
- **style:** Code style improvements (e.g., formatting)
- **refactor:** Code changes that neither fix a bug nor add a feature
- **test:** Adding or improving tests
- **chore:** Routine tasks like dependency updates

### Scope
Optional but recommended. Indicates which part of the project is affected (e.g., algorithm, emitter, registry, socket)

### Subject
A short summary (imperative form, present tense) describing the change.

---

## Linear History and Merge Strategy

### Linear History

To maintain a clean and linear Git history, we use **rebasing** rather than merging for feature branches. This ensures that all commits are orderly and follow a chronological sequence.

1. **Always rebase your branch** on the latest `develop` or `main` branch:
   ```
   git checkout feature/my-new-feature
   git fetch origin
   git rebase origin/develop
   ```

2. **Resolve conflicts** if any appear during the rebase:
   ```
   # After resolving conflicts
   git add .
   git rebase --continue
   ```

3. **Force push** to update your branch (because history is rewritten):
   ```
   git push --force
   ```

---

## Pull Requests and Merging Process

1. **Open a Pull Request (PR)**  
   - Target: `develop` for feature/bugfix branches  
   - Target: `main` for hotfixes

2. **Review Process:**  
   - At least one team member must review your PR.
   - Ensure all tests pass before requesting a review.

3. **Rebase if needed:**  
   If `develop` has progressed since you started your feature, **rebase** your branch before merging.

4. **Squash and Merge:**  
   Use **squash and merge** to ensure a linear history on the `develop` and `main` branches.

5. **Tagging Releases:**  
   For releases, the maintainer will tag the `main` branch:
   ```
   git tag -a v1.0.0 -m "Release version 1.0.0"
   git push origin v1.0.0
   ```

---

## Commands Summary

- **Create a new branch:**
    ```
    git checkout -b feature/bst-insert
    ```

- **Rebase your branch:**
    ```
    git fetch origin
    git rebase origin/develop
    ```

- **Squash commits:**
    ```
    git rebase -i HEAD~<n>
    ```

- **Force push after rebasing:**
    ```
    git push --force
    ```

---

## Best Practices

- **Commit frequently:** Make small, incremental commits with meaningful messages.
- **Keep PRs focused:** Avoid working on multiple issues in a single branch.
- **Update branches regularly:** Rebase frequently to avoid large merge conflicts.
- **Avoid direct commits to `main` or `develop`.** All changes should go through pull requests.
- **Keep branches short-lived:** Merge feature and bugfix branches as soon as they are complete and reviewed.
- **Ensure modularity and isolation:** Keep logic self-contained within algorithms and event emitters.

---
