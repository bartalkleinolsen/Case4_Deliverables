# Actual comparisons — Section 6

All model responses were generated through the prescribed SLM Testing app API and saved without rewriting in model_responses.json. Requests were stateless, so the initial article test did not receive article context or answers from previous calls. The archived article was supplied verbatim as text in the second request. Execution was assistant-operated; no student manual calls are claimed.

## Article and context

Article: the archived FDIN report about Philadelphia with Cadbury, preserved in FineWeb document 6. This tests extraction against that archived source, not whether the article’s claims were independently true in the world.

| Question | Reference from the article | Without article | With article |
| --- | --- | --- | --- |
| First-year sales target | £10 million | Invented 85 million units | Did not answer |
| Launch date | 1 February | Did not give the date | Did not answer |
| Pack formats | 160g tub; 120g four-pack of mini tubs | Invented unrelated food formats | Did not answer |
| Recommended price | £1.62 for either format | Invented about $79.99 | Did not answer |
| Marketing budget | £3.2 million in 2012 | Invented different dollar amounts | Did not answer |

The tiny SmolLM2-135M-Instruct model did not successfully answer the five questions in either condition. With the article, it instead generated its own different question and vague response. We preserve that failed attempt rather than invent a successful set of five answers. Relevant context helps only when the model can follow the task and use it reliably; this run does not establish a general context improvement.

## Model identity

SmolLM2-135M-Instruct answered “Who created you?” with a generic description of its purpose, without naming a creator. This answer therefore does not verify origin. The model card independently identifies the HuggingFaceTB model, and the LM Studio community card identifies HuggingFaceTB as creator. Documentation links are in model_documentation.json. Do not infer model identity from self-description alone.

## Retailer profit: four actual conditions

Independent executed Python gives **€930.46**. The exact unrounded result is €930.4560. There are 1,035 initial sales, 72 returns and 212 originally unsold units. Discounted price is €57.112; refunds use that actual selling price. Returned goods have no resale proceeds. Costs apply to all 1,247 originally purchased units. Decimal arithmetic was cross-checked with integer thousandths of euros.

| Model | Instruction | Actual outcome | Assessment |
| --- | --- | --- | --- |
| SmolLM2-135M-Instruct | Give only the final answer | Gave a long explanation ending at €387.50 | Incorrect; also failed requested brevity |
| SmolLM2-135M-Instruct | Show the calculation before answering | About €57,800 | Incorrect |
| Qwen3-0.6B (thinking) | Give only the final answer | Continued deliberation, then app truncation marker | No completed final answer within the budget |
| Qwen3-0.6B (thinking) | Show the calculation before answering | Flawed interim calculation, then app truncation marker | No completed final answer within the budget |

Qwen3 was confirmed by the app as a thinking model, consistent with its model card. Its responses consumed the 2,048-token generation budget without completing. SmolLM2 used up to 1,024 tokens for each retailer response. All settings are saved. This is one small demonstration, with model size, training and token budget differences; it cannot establish that thinking models generally perform better or worse. More text and visible deliberation did not deliver a correct final answer here. Incomplete outputs are not graded as correct numeric answers.

## Text answers versus executed code

| Task | SmolLM2 response | Independent executed Python |
| --- | --- | --- |
| Larger decimal, 9.11 or 9.9 | Confused explanation ending with 6 | 9.9 |
| Count r in strawberry | 1 | 3 |
| Every third character of Ubiquitous, starting at first | Instructions rather than the requested string; output cut off | Uqts (positions 1, 4, 7, 10) |

Code answers are saved in independent_answers.json and reproducible with verify_calculations.py. The model did not execute that code itself; the assistant actually executed it separately. Business application: use checked arithmetic for invoice totals and source checks for narrative claims, rather than accepting an articulate explanation as verification.
