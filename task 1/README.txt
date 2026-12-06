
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
