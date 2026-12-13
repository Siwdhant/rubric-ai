DECISION-One test needs only One Check
Superseded by Decision 2.

REASON-for some tests we dont need mulitple checks, for example-If user asks only for specific number of questions, only one check is needed to check the count of questions

Tradeoff-If multiple checks needed for one input, we have to write same input for multiple tests



## Decision 2: A test has a list of checks, a score and its own threshold

Decision: One test can now have multiple checks. The test gets a score based on how many checks passed, and each test has its own threshold.

Reason: If multiple things are asked in the same input, multiple checks are needed on that one test. This way we don't have to create multiple tests for the same input. A test with a single check (like an empty input) needs a strict threshold, while a test with many checks (like count, keyword and level) can pass with a partial score.

Trade-off: Every test needs its own threshold, so I have to decide it each time I write a test. Also, when a test has several checks, I have to think about which check matters more, because right now all checks count equally in the score.

Open question: Should some checks count more than others in the score (for example, a wrong question count should matter more than a slightly off level)? To be decided later.

## Decision 3: Test cases are written in YAML files

Decision: Test cases are written as YAML files.

Reason: YAML is easy for humans to read and understand.

Trade-off: A small indentation mistake can break the file, and Python needs a separate library to read YAML (JSON is built in).