# Code Style Guidelines

## Imports
- All imports must be placed at the top of the file
- If placing imports at the top causes circular imports, it indicates unreasonable code design requiring adjustment
- Use relative imports within qt_store package: `from qt_store import driver, logger, scheduler`
- Use absolute imports for external packages
- Group imports: standard library, third-party, local
- Use `from __future__ import annotations` for forward references (if needed)
- `TYPE_CHECKING` import for type hints that shouldn't be imported at runtime

## Formatting
- Use ruff format (compatible with black)
- 4-space indentation
- Line length: 88 characters (ruff default)
- Use `typing.cast()` for type narrowing instead of # type: ignore
- Use f-strings for string formatting: `f"{year}{month:02d}{day:02d}"`

## Type Hints
- Python 3.12+ syntax: use `Optional[T]` instead of `T | None`
- Use `Literal[T]` for constrained values: `Literal["DEBUG", "INFO", "WARNING", "ERROR"]`
- Return type annotations on all functions
- Use `Optional[T]` for nullable fields in Pydantic models

## Naming Conventions
- Classes: PascalCase (e.g., `DaemonTask`, `BaseModel`)
- Functions/variables: snake_case (e.g., `setup`, `get_settings`)
- Constants: UPPER_SNAKE_CASE (e.g., `_CLIENT`, `LOG_LEVELS`)
- Private members: underscore prefix (e.g., `_data`, `_CLIENT`)
- Protected members: single underscore prefix for package internal
- Module names: snake_case (e.g., `trade_calendar.py`)

## Error Handling
- Custom exceptions inherit from `RuntimeError` or `ValueError`
- Define exceptions in `qt_store/exceptions.py`
- Use `ComponentNotInitializedError` when accessing uninitialized components
- Use descriptive error messages with f-strings: `f"{component_name} not initialized"`
- Use `raise ValueError()` for invalid inputs
- Use `logger.exception()` in catch blocks for full stack traces

## Docstrings
- Use Chinese descriptions for business logic
- Format:
  ```python
  """
  @Author: name
  @Date: YYYY-MM-DD
  Description in Chinese
  """
  ```
- Docstrings on classes and public methods
- Key functions and important steps must include inline comments in Chinese explaining the logic

## Testing
- Test files: `*_test.py` or `test_*.py`
- Use `async def` for async tests
- Pattern: `asyncio.run(main()) if __name__ == '__main__'`
- Test async generators with `async for`
- **Common/utility functions must have unit test coverage**
- Write tests for all reusable functions in `tools/` directory
- Test files are located in `__tests__` directory
