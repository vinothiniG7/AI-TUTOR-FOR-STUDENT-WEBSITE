from chatbot_engine import ChatbotEngine
from roadmap_data import ROADMAPS

engine = ChatbotEngine(ROADMAPS)

def test_query(message, context=None):
    print(f"\nUser ('{context}'): {message}")
    response = engine.get_response(message, context)
    print(f"Bot: {response}")

# Test 1: General Greeting
test_query("Hello there")

# Test 2: Context-specific question (Python)
test_query("Tell me about variables", "python")

# Test 3: Specific step query (Python Step 3)
test_query("What is step 3?", "python")

# Test 4: Javascript context
test_query("What involves DOM?", "javascript")

# Test 5: Nonsense query
test_query("How do I bake a cake?", "python")
