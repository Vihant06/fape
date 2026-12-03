from langchain_core.tools import tool


@tool
def square(n: int):
    """Calculate square."""
    return n * n


n = input("Enter Number: ")

permission = input("Permission to the Square tool (yes/no): ")

if permission.lower() == "yes":
    result = square.invoke({"n": n})
    print("Result: ", result)
else:
    print("Permission denied. Tool execution blocked.")
