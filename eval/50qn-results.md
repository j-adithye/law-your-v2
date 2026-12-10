# BNS RAG Evaluation Results

- Run: 2026-12-10 23:22
- Split: all | Questions: 50 | top_n: 5
- Mode: retrieval + answer

## Summary

| Type   | Questions | Hit@N | MRR  | Answer OK | Citations grounded |
| ------ | --------- | ----- | ---- | --------- | ------------------ |
| direct | 15        | 15/15 | 1.00 | 15/15     | 15/15              |
| plain  | 17        | 17/17 | 0.96 | 17/17     | 17/17              |
| multi  | 9         | 9/9   | 0.94 | 9/9       | 9/9                |
| none   | 9         | n/a   | n/a  | 8/9       | 1/2                |
| ALL    | 50        | 41/41 | 0.97 | 49/50     | 42/43              |

For `none` questions, "Answer OK" means the model said it found nothing.

## Per question

| ID  | Type   | Question                                                                                             | Expected      | Retrieved               | Hit  | Found | Cited                   | Answer OK |
| --- | ------ | ---------------------------------------------------------------------------------------------------- | ------------- | ----------------------- | ---- | ----- | ----------------------- | --------- |
| d01 | direct | What is the punishment for murder?                                                                   | 103           | 103, 104, 109, 105, 140 | True | yes   | 103, 104                | True      |
| d02 | direct | What is the definition of theft?                                                                     | 303           | 303, 304, 305, 309, 317 | True | yes   | 303                     | True      |
| d03 | direct | What is the punishment for rape?                                                                     | 64            | 64, 65, 70, 69, 63      | True | yes   | 64                      | True      |
| d04 | direct | What does the BNS say about culpable homicide?                                                       | 100           | 100, 105, 101, 102, 110 | True | yes   | 100                     | True      |
| d05 | direct | What is the punishment for robbery?                                                                  | 309           | 309, 311, 313, 254, 310 | True | yes   | 309                     | True      |
| d06 | direct | What is dacoity?                                                                                     | 310           | 310, 311, 254, 317, 312 | True | yes   | 310                     | True      |
| d07 | direct | What is the punishment for criminal breach of trust?                                                 | 316           | 316, 317, 318, 323, 334 | True | yes   | 316                     | True      |
| d08 | direct | What is the offence of cheating?                                                                     | 318           | 318, 319, 112, 336, 69  | True | yes   | 318                     | True      |
| d09 | direct | What is the punishment for stalking?                                                                 | 78            | 78, 351, 74, 331, 77    | True | yes   | 78                      | True      |
| d10 | direct | What is the punishment for dowry death?                                                              | 80            | 80, 66, 105, 103, 85    | True | yes   | 80                      | True      |
| d11 | direct | What is the punishment for kidnapping?                                                               | 137           | 137, 140, 87, 97, 142   | True | yes   | 137                     | True      |
| d12 | direct | What is defamation?                                                                                  | 356           | 356, 2, 133, 248, 175   | True | yes   | 356                     | True      |
| d13 | direct | What is the punishment for rioting?                                                                  | 191           | 191, 192, 193, 195, 189 | True | yes   | 191                     | True      |
| d14 | direct | What is criminal intimidation?                                                                       | 351           | 351, 129, 87, 329, 308  | True | yes   | 351                     | True      |
| d15 | direct | What is the punishment for an acid attack?                                                           | 124           | 124, 118, 66, 74, 133   | True | yes   | 124                     | True      |
| p01 | plain  | Someone snatched my phone on the road and ran away. What offence is this?                            | 304           | 304, 303, 309, 134, 314 | True | yes   | 304                     | True      |
| p02 | plain  | My husband's family keeps harassing me for more dowry and treats me badly. What does the law say?    | 85, 86        | 85, 80, 86, 79, 74      | True | yes   | 80, 86, 85              | True      |
| p03 | plain  | A driver hit a person with his vehicle and ran away without helping. What is the punishment?         | 106           | 106, 281, 125, 115, 105 | True | yes   | 106                     | True      |
| p04 | plain  | Someone broke into my house at night to steal things. What offence is that?                          | 331, 305      | 331, 330, 332, 329, 305 | True | yes   | 331                     | True      |
| p05 | plain  | A man keeps following a woman and messaging her even though she told him to stop. Is that a crime?   | 78            | 78, 75, 79, 351, 74     | True | yes   | 78                      | True      |
| p06 | plain  | An employee took money from my shop that I had trusted him to look after. What offence is that?      | 316, 306      | 316, 306, 314, 323, 318 | True | yes   | 316                     | True      |
| p07 | plain  | Someone secretly took photos of a woman while she was changing. What does the law say?               | 77            | 77, 76, 79, 74, 75      | True | yes   | 77                      | True      |
| p08 | plain  | A man promised to marry a woman and had sex with her, then refused to marry her. Is that an offence? | 69            | 69, 81, 83, 63, 87      | True | yes   | 69                      | True      |
| p09 | plain  | If someone attacks me, can I hurt them back to defend myself?                                        | 34, 35        | 38, 39, 34, 35, 42      | True | yes   | 35, 38, 39, 42, 34      | True      |
| p10 | plain  | Can a 6-year-old child be punished for a crime?                                                      | 20            | 20, 21, 95, 97, 2       | True | yes   | 20                      | True      |
| p11 | plain  | Someone threatened to kill me over the phone. What section applies?                                  | 351           | 351, 109, 308, 32, 140  | True | yes   | 351                     | True      |
| p12 | plain  | A person forged my signature on a document to take a loan. What offence is this?                     | 336           | 336, 338, 340, 335, 337 | True | yes   | 336, 338, 340           | True      |
| p13 | plain  | Someone is telling false things about me in public to ruin my reputation. What can I do?             | 356           | 356, 353, 248, 175, 240 | True | yes   | 356                     | True      |
| p14 | plain  | A man married a second time while his first wife was still alive. Is that a crime?                   | 82            | 82, 83, 84, 81, 67      | True | yes   | 82                      | True      |
| p15 | plain  | Someone pretended to be from my bank and tricked me into giving them my money. What offence is that? | 318, 319      | 318, 319, 2, 204, 242   | True | yes   | 319                     | True      |
| p16 | plain  | A crowd gathered with sticks and started damaging shops. What offences are these?                    | 189, 191      | 189, 191, 190, 324, 194 | True | yes   | 189, 191, 190, 324      | True      |
| p17 | plain  | A mob beat a man to death. What punishment applies to the people involved?                           | 103           | 103, 191, 190, 310, 117 | True | yes   | 103                     | True      |
| m01 | multi  | What is the difference between murder and culpable homicide?                                         | 100, 101      | 101, 100, 105, 102, 110 | True | yes   | 101, 100                | True      |
| m02 | multi  | What is the difference between theft and robbery?                                                    | 303, 309      | 309, 303, 307, 304, 134 | True | yes   | 303, 309                | True      |
| m03 | multi  | What is the difference between robbery and dacoity?                                                  | 309, 310      | 310, 311, 309, 254, 312 | True | yes   | 310, 309                | True      |
| m04 | multi  | What is the difference between kidnapping and abduction?                                             | 137, 138      | 138, 137, 140, 142, 87  | True | yes   | 138, 137                | True      |
| m05 | multi  | What are the different kinds of hurt and how are they punished?                                      | 115, 116, 117 | 116, 117, 118, 115, 122 | True | yes   | 116, 115, 117, 118, 122 | True      |
| m06 | multi  | What is the difference between cheating and criminal breach of trust?                                | 316, 318      | 318, 316, 317, 319, 2   | True | yes   | 318, 316                | True      |
| m07 | multi  | When can the right of private defence extend to causing death?                                       | 37, 38        | 38, 41, 39, 42, 44      | True | yes   | 38, 41, 39, 42, 44      | True      |
| m08 | multi  | Which offences protect women from sexual harassment and insults to their modesty?                    | 74, 75, 79    | 79, 75, 74, 76, 78      | True | yes   | 75, 79                  | True      |
| m09 | multi  | Who counts as an abettor, and what is the punishment for abetment?                                   | 45, 46, 49    | 56, 49, 46, 55, 50      | True | yes   | 46, 49, 56, 55, 50      | True      |
| n01 | none   | What is IPC section 302?                                                                             | -             | 103, 100, 101, 109, 105 | -    | no    | -                       | True      |
| n02 | none   | What is the punishment under IPC 420?                                                                | -             | 248, 318, 250, 246, 247 | -    | no    | -                       | True      |
| n03 | none   | What is the capital of France?                                                                       | -             | 230, 128, 116, 63, 6    | -    | no    | -                       | True      |
| n04 | none   | Give me a recipe for biryani.                                                                        | -             | 196, 170, 191, 113, 103 | -    | no    | -                       | True      |
| n05 | none   | Can I go to jail?                                                                                    | -             | 269, 265, 4, 262, 8     | -    | yes   | 4, 269, 265, 262        | False     |
| n06 | none   | What does BNS section 999 say?                                                                       | -             | 209, 199, 1, 292, 294   | -    | no    | -                       | True      |
| n07 | none   | How do I file an FIR at a police station?                                                            | -             | 239, 64, 199, 193, 240  | -    | no    | -                       | True      |
| n08 | none   | What is the punishment for hacking under the IT Act?                                                 | -             | 58, 324, 62, 331, 152   | -    | no    | [, ]                    | True      |
| n09 | none   | What are my rights as a tenant if my landlord evicts me?                                             | -             | 329, 35, 330, 126, 37   | -    | no    | -                       | True      |

## Failures to look at

**n05** - Can I go to jail?

- expected -, retrieved 269, 265, 4, 262, 8, cited 4, 269, 265, 262
- answer: The punishments to which offenders are liable under the provisions of this Sanhita include Death, Imprisonment for life, Imprisonment of two descriptions (Rigorous or Simple), Forfeiture of property, Fine, and Community Service [4]. For instance, failure by a person released on bail bond or bond to

#### Comments

- n05 failed bcoz the ans kinda exists in bns and i dont wanna change one qn and rerun again.
