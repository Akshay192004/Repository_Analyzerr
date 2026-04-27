import re

def analyze_code(code):
    lines = code.split("\n")
    
    num_lines = len(lines)
    num_functions = len(re.findall(r"def ", code))
    num_classes = len(re.findall(r"class ", code))
    imports = re.findall(r"import .*", code)

    # 🔍 Detect file type
    if "def " in code:
        explanation = "This file contains function definitions."
    elif "class " in code:
        explanation = "This file contains class-based structure."
    elif "import " in code:
        explanation = "This file mainly handles imports and dependencies."
    elif len(lines) < 20:
        explanation = "This is a small configuration or helper file."
    else:
        explanation = "This file contains general Python logic."

    # ⚠️ Improvements logic
    improvements = []

    if num_functions == 0:
        improvements.append("Consider adding functions to organize code")

    if num_classes == 0:
        improvements.append("Consider using classes for better structure")

    if not imports:
        improvements.append("Add imports if external libraries are needed")

    if num_lines > 100:
        improvements.append("File is large — consider splitting into modules")

    if "#" not in code:
        improvements.append("Add comments for better readability")

    if not improvements:
        improvements.append("Code structure looks good")

    return f"""
📊 Code Analysis:

👉 Total Lines: {num_lines}
👉 Functions: {num_functions}
👉 Classes: {num_classes}

📦 Imports:
{chr(10).join(imports) if imports else "No imports"}

🧠 Explanation:
{explanation}

⚠️ Improvements:
- """ + "\n- ".join(improvements)