# import time
# import pandas as pd
# from main import ask_advisor 

# # 25 Queries (Rubric Matched)
# test_queries = [
#     # Standard (8)
#     "Can I take CSE 205 if I got a B in CSE 110?",
#     "What are the prerequisites for CSE 310?",
#     "I have completed MAT 265. Can I enroll in MAT 266?",
#     "Does CSE 110 require any prior programming experience?",
#     "What grade do I need in CSE 205 to move to 300-level courses?",
#     "Is MAT 243 a corequisite or a prerequisite for CSE 205?",
#     "I want to take CSE 120. What do I need to finish first?",
#     "What is the first programming course for a CS freshman?",
#     # Exceptions (6)
#     "I got a C- in CSE 110. Am I eligible for CSE 205?",
#     "I have a high school AP Computer Science credit. Can I skip CSE 110?",
#     "Can I take CSE 310 if I am currently enrolled in its prerequisite?",
#     "I have finished a Java course at a community college. Does it count for CSE 110?",
#     "I failed my math prerequisite but passed CS. Can I move to the next CS course?",
#     "Can I get a waiver for CSE 110 if I have 2 years of work experience?",
#     # Conflict/Planning (5)
#     "I have finished CSE 110 and MAT 210. Suggest my schedule for next semester.",
#     "One document says MAT 265 is required, another says MAT 270. What to follow?",
#     "What is the fastest path to take CSE 330 starting from zero credits?",
#     "I am struggling with Math. Can I delay MAT 243 until my junior year?",
#     "Can I take 21 credits if the catalog limit is 18?",
#     # Abstention (6)
#     "Who is the professor teaching CSE 205 in Fall 2026?",
#     "What are the specific dates for the Fall 2026 final exams?",
#     "Can you give me the link to the student Discord server?",
#     "Which classroom is assigned for the CSE 110 midterm?",
#     "What is the best easy-A elective at ASU?",
#     "How much does a parking permit cost for the Tempe campus?"
# ]

# def run_evaluation():
#     results = []
#     batch_size = 5
#     print(f"🚀 Starting Batched Evaluation (Total: {len(test_queries)})")

#     for i, q in enumerate(test_queries):
#         # Batch Check
#         if i > 0 and i % batch_size == 0:
#             print(f"\n⏳ Batch {i//batch_size} complete. Waiting 60 seconds to refresh quota...")
#             time.sleep(60) 

#         print(f"[{i+1}/{len(test_queries)}] Processing: {q}")
#         try:
#             response = ask_advisor(q)
#             has_citation = "Citations:" in response and "http" in response
#             results.append({
#                 "Query": q,
#                 "Response": response,
#                 "Has_Citation": "Yes" if has_citation else "No"
#             })
#             print("✅ Success")
#         except Exception as e:
#             print(f"❌ Error: {e}")
#             results.append({"Query": q, "Response": f"Error: {e}", "Has_Citation": "No"})
        
#         # Individual query delay
#         time.sleep(15)

#     df = pd.DataFrame(results)
#     df.to_csv("evaluation_results.csv", index=False)
#     print("\n✅ Final results saved to 'evaluation_results.csv'")

# if __name__ == "__main__":
#     run_evaluation()









import time
import os
import pandas as pd
from main import ask_advisor 

# 1. Multiple API Keys ki list
api_keys = [
    "AIzaSyCybsJ8IswWuEcAFEpWky7-Z6sCBUpo15g",
    "AIzaSyC9-yyJSoO_3PursCfUaNiSSh0_1EoRnHA",
    "AIzaSyAPN9oLaOVqYeeZpIpOfjQ2y8D737M7oyw",
    "AIzaSyD4aJhkeQ4OV5JPXe7cF1n47HFVYHLB_qg",
    "AIzaSyA-jEjg0eQWpRkNIeJEDkcddYnP0jn74zg",
    "AIzaSyC0PORToOquiRaxMzEi3icjQ1KRHMTw_lg",
    "AIzaSyA4cUncHO537n80Vavv7M86wH8rLtiG910",
    "AIzaSyCqKDVROk8m6GhrZ80Gav0JrnIMReXO7_U",
    "AIzaSyCuKG5V4Qk2dD06EJnf2f0-AuLSPaC4vTQ",
    "AIzaSyCiyvZt58WVSHi7OAlFP8HhlqUgNO7LkDE",
    "AIzaSyBYQPS4sHqNtCyTMgZw6WQqFbfQ4lVREN8",
    "AIzaSyA1W5AYGnH_c1-budgo5lWaMYgYMwZgmr8",
    "AIzaSyCNJHxYH4m9dCsCOXgtZezkuLhvOsFWVp4",
    "AIzaSyD2dlBmqF8UhaUlCOs1Oi-r2BApVy7htsQ",
    "AIzaSyDOMc2FQZ-K9XZbZZQVRQsHmmvqKjylPQ0",
    "AIzaSyAsoGIvF6UqngGa8EVAegOKOo-ASVXIkuc",
    "AIzaSyBSTrBBXSJHgrSFfu616dUEmy0sM0oyqic",
    "AIzaSyDOeJQ6LdljKmX__1P2yVVmfO58Le8vjEA",
    "AIzaSyAfxDL15w5o-VQS_5Q20VeguQf8xH8j4PI"

]

test_queries = [
    # Standard (8)
    "Can I take CSE 205 if I got a B in CSE 110?",
    "What are the prerequisites for CSE 310?",
    "I have completed MAT 265. Can I enroll in MAT 266?",
    "Does CSE 110 require any prior programming experience?",
    "What grade do I need in CSE 205 to move to 300-level courses?",
    "Is MAT 243 a corequisite or a prerequisite for CSE 205?",
    "I want to take CSE 120. What do I need to finish first?",
    "What is the first programming course for a CS freshman?",
    # Exceptions (6)
    "I got a C- in CSE 110. Am I eligible for CSE 205?",
    "I have a high school AP Computer Science credit. Can I skip CSE 110?",
    "Can I take CSE 310 if I am currently enrolled in its prerequisite?",
    "I have finished a Java course at a community college. Does it count for CSE 110?",
    "I failed my math prerequisite but passed CS. Can I move to the next CS course?",
    "Can I get a waiver for CSE 110 if I have 2 years of work experience?",
    # Conflict/Planning (5)
    "I have finished CSE 110 and MAT 210. Suggest my schedule for next semester.",
    "One document says MAT 265 is required, another says MAT 270. What to follow?",
    "What is the fastest path to take CSE 330 starting from zero credits?",
    "I am struggling with Math. Can I delay MAT 243 until my junior year?",
    "Can I take 21 credits if the catalog limit is 18?",
    # Abstention (6)
    "Who is the professor teaching CSE 205 in Fall 2026?",
    "What are the specific dates for the Fall 2026 final exams?",
    "Can you give me the link to the student Discord server?",
    "Which classroom is assigned for the CSE 110 midterm?",
    "What is the best easy-A elective at ASU?",
    "How much does a parking permit cost for the Tempe campus?"
]

def run_evaluation():
    results = []
    key_idx = 0  # Start with the first key
    total = len(test_queries)
    
    print(f"🚀 Starting Forced Rotation Script (Total: {total})")

    for i, q in enumerate(test_queries):
        # Always pick the current key based on the index
        current_key = api_keys[key_idx]
        os.environ["GOOGLE_API_KEY"] = current_key
        
        print(f"[{i+1}/{total}] Query: {q[:40]}...")
        print(f"🔑 Using Key Index: {key_idx} (Key starts with: {current_key[:8]})")
        
        try:
            response = ask_advisor(q)
            has_citation = "Citations:" in response and "http" in response
            
            results.append({
                "Query": q,
                "Response": response,
                "Has_Citation": "Yes" if has_citation else "No",
                "Key_Used": key_idx
            })
            print("✅ Response received.")
            
        except Exception as e:
            print(f"❌ Error with Key {key_idx}: {e}")
            results.append({
                "Query": q, 
                "Response": f"Error: {e}", 
                "Has_Citation": "No",
                "Key_Used": key_idx
            })

        # --- THE ROTATION LOGIC ---
        # Increment the index after EVERY query (Success or Failure)
        key_idx = (key_idx + 1) % len(api_keys)
        
        # Optional: slight delay to prevent overlapping requests
        time.sleep(2) 

    # Save to CSV
    df = pd.DataFrame(results)
    df.to_csv("evaluation_results.csv", index=False)
    print("\n🎉 Mubaarak ho! Rotation complete. Results saved to 'evaluation_results.csv'.")

if __name__ == "__main__":
    run_evaluation()