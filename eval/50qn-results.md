# BNS RAG Evaluation Results

- Run: 2026-12-02 22:52
- Split: dev | Questions: 5 | top_n: 5
- Mode: retrieval + answer

## Summary

| Type   | Questions | Hit@N | MRR  | Answer OK | Citations grounded |
| ------ | --------- | ----- | ---- | --------- | ------------------ |
| direct | 5         | 5/5   | 1.00 | 2/5       | 2/2                |
| ALL    | 5         | 5/5   | 1.00 | 2/5       | 2/2                |

For `none` questions, "Answer OK" means the model said it found nothing.

## Per question

| ID  | Type   | Question                                       | Expected | Retrieved               | Hit  | Found | Cited    | Answer OK |
| --- | ------ | ---------------------------------------------- | -------- | ----------------------- | ---- | ----- | -------- | --------- |
| d01 | direct | What is the punishment for murder?             | 103      | 103, 104, 109, 105, 140 | True | yes   | 103, 104 | True      |
| d02 | direct | What is the definition of theft?               | 303      | 303, 304, 305, 309, 317 | True | no    | -        | False     |
| d04 | direct | What does the BNS say about culpable homicide? | 100      | 100, 105, 101, 102, 110 | True | yes   | 100      | True      |
| d05 | direct | What is the punishment for robbery?            | 309      | 309, 311, 313, 254, 310 | True | no    | -        | False     |
| d06 | direct | What is dacoity?                               | 310      | 310, 311, 254, 317, 312 | True | no    | -        | False     |

## Failures to look at

**d02** - What is the definition of theft?

- expected 303, retrieved 303, 304, 305, 309, 317, cited -

**d05** - What is the punishment for robbery?

- expected 309, retrieved 309, 311, 313, 254, 310, cited -

**d06** - What is dacoity?

- expected 310, retrieved 310, 311, 254, 317, 312, cited -
