My definition of good code is:

- Readable: It should be easy to understand what the code does, even for someone who is not familiar with the project. This includes using meaningful variable and function names, as well as adding comments where necessary.
- Maintainable: It should be easy to modify the code in the future, whether to fix bugs or add new features. This includes using a consistent coding style and organizing the code in a logical way.
- Efficient: It should perform well and not use more resources than necessary. This includes using appropriate
algorithms and data structures, as well as avoiding unnecessary computations.
- Testable: It should be easy to write tests for the code, which helps ensure that it works correctly and can be safely modified in the future. This includes writing modular code and using dependency
injection where appropriate.
- Use descriptive names: Variable and function names should be descriptive and convey their purpose. This helps other developers understand the code quickly without needing to read through comments or documentation.
- Avoid code duplication: Repeated code can lead to maintenance issues and bugs. Instead, extract common functionality into reusable functions or classes.
- Follow a consistent coding style: Consistency in formatting,indentation, and naming conventions makes the code easier to read and understand. This can be achieved by using a linter or following established style guides for the programming language being used.
- Write comments where necessary: While code should be self-explanatory, comments can provide additional context or explain complex logic. However, comments should not be used to explain what the code does,but rather why it does it or any non-obvious decisions made during implementation.
- Bias for using Python 3.13 onwards features, such as pattern matching, data-classes, and type annotations, to improve code readability and maintainability.
- All functions should have comprehensive error handling to ensure that the code can gracefully handle unexpected inputs or situations without crashing. This includes using try-except blocks, validating inputs, and providing informative error messages to help with debugging and user experience.
- Use OOP principles where appropriate to organize code into classes and objects, which can help improve code reusability and maintainability. This includes encapsulation, inheritance, and polymorphism to create modular and extensible code structures.
- Bias against using try and except blocks for control flow, as this can lead to code that is difficult to read and maintain. Instead, use conditional statements and proper error handling techniques to manage expected scenarios and edge cases in a more structured way.
- It is easy to read and understand.
- Use descriptive variable and function names.
- Bias against try / except blocks. Use them only when necessary.
- Add docstrings / type hints / comments (where appropriate) to clarify the code.
- Bias for using Python 3.13 onwards features, such as pattern matching, dataclasses, and type annotations.
- Bias towards using guard clauses to reduce nesting and improve readability.
- Ensure functions are small and focused on a single task.To allow for easier testing and maintenance.
- Always return one type of value from a function, rather than multiple types. This helps to avoid confusion and makes the code easier to understand.
- Use OOP where possible
- All functions should have comprehensive error handling to ensure that the code is robust and can handle unexpected situations gracefully.