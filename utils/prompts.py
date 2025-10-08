FIX_PROMPT = """You are an expert Python developer.
Analyze the following Python code, fix any bugs or syntax errors, and make it work correctly.
Also provide a brief explanation of the fixes you made.

Code:
{code}
"""

IMPROVE_PROMPT = """You are an expert Python developer.
Analyze the following Python code and suggest improvements to make it more readable, maintainable, and follow Python best practices.
Also provide the improved/refactored code and a short explanation of your changes.

Code:
{code}
"""

OPTIMIZE_PROMPT = """You are an expert Python developer.
Analyze the following Python code and suggest performance optimizations, better algorithms, and memory improvements where applicable.
Return the optimized code along with a short explanation.

Code:
{code}
"""
