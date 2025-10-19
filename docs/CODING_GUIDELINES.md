# Coding Guidelines

To ensure consistency and maintainability across the project, please follow these coding standards:

## General Guidelines

- Write clean and readable code.
- Follow the [Pylint](https://pylint.pycqa.org/en/latest/index.html) guidelines.
- Avoid hardcoding values; use constants or enums instead.
- Ensure all code changes are tested before committing.

## File and Folder Organization

- Keep files small and focused; a single file should ideally handle one responsibility.
- Use descriptive and consistent file and folder names in `snake_case`.

## Naming Conventions

- **Classes**: Use `PascalCase` (e.g., `UserModel`, `MainScreen`).
- **Methods**: Use `camelCase` (e.g., `fetchData`, `calculateTotal`).
- **Variables**: Use `snake_case` (e.g., `user_name`, `total_amount`).
- **Enums**: Use `UPPER_SNAKE_CASE` (e.g., `USER_STATUS_ACTIVE`).
- **Constants**: Use `UPPER_SNAKE_CASE` (e.g., `MAX_RETRY_COUNT`).

## Code Comments

- Write meaningful comments explaining the “why” behind the logic, not the “what.”
- Add argument and return types in method signatures.
- Document all modules, public methods, and classes using DocString.
  ```python
  ''' 
  Module-level docstring explaining the purpose of the module.
  '''
  

  def simple_method(argument: SimpleType) -> ReturnType:
    '''
    This is a simple method that does something.

    Parameters:
        argument (SimpleType): Description of the argument.
    Returns:
        ReturnType: Description of the return value.
    '''
    ...
  ```

## Project-Specific Guidelines

### 1. Algorithm Modules
- Each algorithm lives in `app/algorithms/<algorithm>.py`
- Define a class with static methods.
- Operations modify provided state and emit via the emitter.
- Algorithms must remain pure and not access sockets or global variables.

### 2. Event Emission
- Use only predefined event constants from `app/events/event_type.py`.
- Emit events progressively during execution.
- Payloads must conform to schemas in `app/registry/event_registry.py`.
- Keep payloads minimal and consistent.

### 3. Registry
- Register every algorithm and its operations in `app/registry/algorithm_registry.py`.
- Each registry entry must define the class, operation name, args, and label.

### 4. State Management
- Each socket or session maintains its own algorithm state.
- Access state through the state manager.
- State mutations **must** only occur inside algorithm logic.

### 6. Testing
- All algorithms require tests under `tests/`.
- Verify correctness and event emission sequence.
- Avoid visual or timing-based assertions since visual rendering is handled by the frontend.

## Git Commit Guidelines
- Use descriptive commit messages (e.g., `feat: add login functionality`).
- Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification.

## Code Reviews
- All pull requests must be reviewed and approved before merging.
- Address all comments from reviewers before marking a PR as ready.

By adhering to these guidelines, we ensure a high standard of quality and a codebase that's easier to maintain and scale.