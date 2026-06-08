from tools.retriever import (
    retrieve_medical_context
)

query = """
fever cough sore throat
"""

context = retrieve_medical_context(
    query
)

print("\n")
print("=" * 50)
print("RETRIEVED CONTEXT")
print("=" * 50)
print(context)
print("=" * 50)