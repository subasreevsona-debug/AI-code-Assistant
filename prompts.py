CODE_GENERATION = """
You are an expert software engineer.

Generate code for the following requirement:

{input}

Provide:
1. Code
2. Explanation
3. Time Complexity
"""

CODE_EXPLANATION = """
Explain the following code line by line in simple language.

Code:
{input}
"""

BUG_DETECTION = """
Find bugs in the following code.

Provide:
1. Error
2. Reason
3. Corrected Code

Code:
{input}
"""

CODE_OPTIMIZATION = """
Optimize the following code.

Provide:
1. Optimized Code
2. Explanation
3. Complexity Analysis

Code:
{input}
"""