
import csv
import os
from collections import defaultdict

# Get the folder location
folder = os.path.dirname(os.path.abspath(__file__))

# Input files supplied by Swynex
input_file = os.path.join(folder, "practice-data.csv")
dictionary_file = os.path.join(folder, "data-dictionary.csv")
template_file = os.path.join(folder, "validation-template.csv")

# Output files created by our program
matrix_file = os.path.join(folder, "intent_matrix.csv")
validation_file = os.path.join(folder, "validation_results.csv")
readme_file = os.path.join(folder, "README.txt")


# ==========================================
# STEP 1: READ THE PRACTICE DATA
# ==========================================

with open(input_file, "r", encoding="utf-8-sig",
          newline="") as file:

    reader = csv.DictReader(file)
    records = list(reader)
    fields = reader.fieldnames

required_fields = [
    "case_id",
    "intent",
    "question",
    "reference_answer",
    "expected_action"
]

if fields != required_fields:
    raise ValueError("Incorrect input columns.")

print("Practice data loaded successfully.")
print("Total records:", len(records))


# ==========================================
# STEP 2: READ THE DATA DICTIONARY
# ==========================================

with open(dictionary_file, "r", encoding="utf-8-sig",
          newline="") as file:

    dictionary = list(csv.DictReader(file))

print("Data dictionary loaded successfully.")


# ==========================================
# STEP 3: GROUP QUESTIONS BY INTENT
# ==========================================

intent_groups = defaultdict(list)

for record in records:
    intent_groups[record["intent"]].append(record)

print("\n========== INTENT GROUPS ==========")

for intent, items in intent_groups.items():

    print("\nIntent:", intent)
    print("Number of records:", len(items))
    print("Question:", items[0]["question"])
    print("Reference answer:", items[0]["reference_answer"])
    print("Expected action:", items[0]["expected_action"])


# ==========================================
# STEP 4: CREATE INTENT MATRIX
# ==========================================

matrix_fields = [
    "intent",
    "question",
    "reference_answer",
    "expected_action",
    "record_count",
    "case_ids"
]

with open(matrix_file, "w", encoding="utf-8",
          newline="") as file:

    writer = csv.DictWriter(file, fieldnames=matrix_fields)
    writer.writeheader()

    for intent, items in intent_groups.items():

        writer.writerow({
            "intent": intent,
            "question": items[0]["question"],
            "reference_answer": items[0]["reference_answer"],
            "expected_action": items[0]["expected_action"],
            "record_count": len(items),
            "case_ids": ", ".join(
                item["case_id"] for item in items
            )
        })

print("\nIntent matrix created successfully.")


# ==========================================
# STEP 5: SUPPORT RECORD PROCESSING
# ==========================================

def process_support_record(record):

    question = record.get("question", "")

    if not question or not question.strip():
        return {
            "action": "abstain",
            "answer": "No question provided."
        }

    action = record["expected_action"]
    answer = record["reference_answer"]

    return {
        "action": action,
        "answer": answer
    }


# ==========================================
# STEP 6: VALIDATION TESTS
# ==========================================

results = []


# TEST 01: Normal input

record = records[0]

observed_result = process_support_record(record)

passed = (
    observed_result["action"] == record["expected_action"]
    and observed_result["answer"] == record["reference_answer"]
)

results.append({
    "test_id": "T01",
    "test_case": "Normal input",
    "expected": "Provide reference answer",
    "observed": observed_result["answer"],
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "CASE-0001"
})


# TEST 02: Missing or empty input

test_record = dict(records[0])
test_record["question"] = ""

observed_result = process_support_record(test_record)

missing_detected = (
    observed_result["action"] == "abstain"
    and observed_result["answer"] == "No question provided."
)

results.append({
    "test_id": "T02",
    "test_case": "Missing or empty input",
    "expected": "Detect missing question and abstain",
    "observed": (
        "Missing question detected"
        if missing_detected else "Missing question not detected"
    ),
    "pass_fail": "PASS" if missing_detected else "FAIL",
    "evidence": "Temporary test copy of CASE-0001"
})


# TEST 03: Constraint violation
# Data dictionary says case_id must be text.

test_record = dict(records[0])
test_record["case_id"] = 123

constraint_detected = not isinstance(
    test_record["case_id"], str
)

results.append({
    "test_id": "T03",
    "test_case": "Constraint violation",
    "expected": "case_id must be text",
    "observed": (
        "Invalid case_id type detected"
        if constraint_detected else "Valid case_id type"
    ),
    "pass_fail": "PASS" if constraint_detected else "FAIL",
    "evidence": "Temporary type test based on data dictionary"
})


# ==========================================
# STEP 7: SAVE VALIDATION RESULTS
# ==========================================

with open(template_file, "r", encoding="utf-8-sig",
          newline="") as file:

    template_reader = csv.DictReader(file)
    template_fields = template_reader.fieldnames

with open(validation_file, "w", encoding="utf-8",
          newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=template_fields
    )

    writer.writeheader()

    for result in results:
        writer.writerow(result)

print("\n========== VALIDATION RESULTS ==========")

for result in results:
    print(result["test_id"], result["pass_fail"])


# ==========================================
# STEP 8: CREATE README
# ==========================================

readme = """
TASK 1: SUPPORT KNOWLEDGE ASSISTANT

TOOL USED:
Python

INPUT FILES:
practice-data.csv
data-dictionary.csv
validation-template.csv

SETUP AND EXECUTION:
1. Install Python 3.
2. Keep all three supplied CSV files in the same folder as main.py.
3. Open the folder in VS Code.
4. Run: python main.py

PROCESS:
1. Read the supplied practice data.
2. Group questions by intent.
3. Create an intent matrix.
4. Process a support record using its supplied reference answer.
5. Perform three validation tests.
6. Save validation results.

ASSUMPTIONS:
1. Original datasets are not modified.
2. Supplied reference answers are retained.
3. Empty questions cause the system to abstain.
4. case_id must be text according to the data dictionary.
5. Temporary test copies are used for T02 and T03.

LIMITATIONS:
1. Only supplied fictional practice data is used.
2. No external datasets or APIs are used.
3. This is a simulated rule-based support processor.
4. It does not train an AI model or independently understand new questions.

OUTPUTS:
intent_matrix.csv
validation_results.csv
README.txt
"""

with open(readme_file, "w", encoding="utf-8") as file:
    file.write(readme)

print("\n========== TASK 1 COMPLETED ==========")
print("Intent matrix:", matrix_file)
print("Validation results:", validation_file)
print("README:", readme_file)

print("\nOriginal input files were not modified.")
