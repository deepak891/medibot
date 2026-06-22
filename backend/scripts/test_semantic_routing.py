"""
scripts/test_semantic_routing.py
---------------------------------
Manual smoke-test for the SemanticRouter embedded in chat_router.

Run with:
    $env:PYTHONPATH="src"; .venv\Scripts\python.exe scripts/test_semantic_routing.py
"""

import os
import sys

# Make sure medibot src is importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from semantic_router import Route
from semantic_router.routers import SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder

# ── Build router ────────────────────────────────────────────────────────────
EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

analytical_route = Route(
    name="analytical",
    utterances=[
        "How many patients were admitted this month?",
        "What is the total number of claims submitted?",
        "How many tickets are in each category?",
        "What is the average claim amount?",
        "Show me the count of pending approvals",
        "How many records are there in the database?",
        "Give me a summary of all billing claims",
        "What is the total revenue for this quarter?",
        "How many tickets have been escalated?",
        "List all open maintenance tickets",
        "What is the breakdown of tickets by status?",
        "How many employees are in each department?",
        "Show me the total number of invoices",
        "What is the average resolution time?",
        "Count all critical incidents last week",
        "How many insurance claims were denied this month?",
        "What is the total billing amount for radiology?",
        "How many ICU beds are currently occupied?",
        "What is the number of surgeries performed last quarter?",
        "Show aggregate statistics for maintenance work orders",
        "How many drug dispensing events happened today?",
        "What are the monthly trends in patient complaints?",
        "How many lab tests were ordered this week?",
        "What percentage of claims are still pending?",
        "Give me all claims above 50000",
    ],
)

encoder = HuggingFaceEncoder(name=EMBED_MODEL)
sr = SemanticRouter(
    encoder=encoder,
    routes=[analytical_route],
    auto_sync="local",
)

print(f"\nSemanticRouter ready  (encoder: {EMBED_MODEL})\n")
print("Default thresholds:")
for name, thresh in sr.get_thresholds().items():
    print(f"  {name}: {thresh:.4f}")

# ── Test queries ─────────────────────────────────────────────────────────────
SQL_RAG_ROLES  = {"billing_executive", "admin"}

test_cases = [
    # (question, role_for_test)
    ("How many tickets are in each category?",                "admin"),
    ("How many tickets are in each category?",                "doctor"),
    ("What is the total number of pending billing claims?",   "billing_executive"),
    ("What is the average claim amount for radiology?",       "nurse"),
    ("What is the company leave policy?",                     "employee"),
    ("Explain the infection control guidelines for ICU",      "nurse"),
    ("How many maintenance tickets are escalated?",           "admin"),
    ("Tell me about employee benefits",                       "employee"),
    ("What percentage of claims were denied this quarter?",   "billing_executive"),
    ("How does hand hygiene prevent infection?",              "nurse"),
]

print("\n{:<55} {:<20} {:<12} {:<10}".format(
    "Question (truncated)", "Role", "Route", "-> Backend"
))
print("-" * 105)

for question, role in test_cases:
    result     = sr(question)
    route_name = result.name if result else "no_match"
    is_sql     = route_name == "analytical" and role in SQL_RAG_ROLES
    backend    = "SQL RAG" if is_sql else "Hybrid RAG"
    print("{:<55} {:<20} {:<12} {:<10}".format(
        question[:54], role, route_name or "—", backend
    ))
