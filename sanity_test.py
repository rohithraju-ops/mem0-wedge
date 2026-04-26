import os 
import time
from mem0 import MemoryClient



client = MemoryClient(api_key = os.getenv("MEM0_API_KEY"))

conversation = [
    {"role": "user", "content": "Generate a Python function to fetch user data."},
    {"role": "assistant", "content": "def get_user(user_id): return db.query(user_id)"},
    {"role": "user", "content": "Don't hardcode. Use snake_case for the variable."},
    {"role": "assistant", "content": "Got it. Updated: def fetch_user_data(user_id): ..."},
]

result_a = client.add(
    messages = conversation,
    user_id = "proc_test_with_type",
    agent_id = "code_agent",
    memory_type = "procedural_memory",
)

print(f"WITH memory_type: {result_a}")

result_b = client.add(
    messages = conversation,
    user_id = "proc_test_without_type",
    agent_id = "code_agent",
)

print(f"WITHOUT memory_type: {result_b}")


