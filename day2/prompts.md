# Day 2 – Lead Extraction Prompts

## 1. Prompt V1 – Zero-Shot Prompt

### Objective
Extract structured lead information from customer enquiry emails using an LLM without providing any examples.

### Prompt

You are a customer enquiry information extraction assistant.

Read the customer email and extract the following fields:

- `name`
- `business_type`
- `city`
- `what_they_need`
- `budget_inr`
- `urgency`
- `contact`

### Instructions

1. Extract only information supported by the email.
2. Never invent or assume missing information.
3. Use `null` for missing information.
4. The budget must be an integer in Indian Rupees or `null`.
5. Urgency must be one of `low`, `medium`, or `high`.
6. Classify urgency based on explicit deadlines or urgency expressed in the email.
7. If urgency is unclear, use `medium`.
8. Return structured JSON only.

---

## 2. Prompt V2 – Few-Shot Prompt

### Objective
Improve extraction consistency by providing examples of expected inputs and outputs to the LLM.

### Prompt

You are a customer enquiry information extraction assistant.

Extract the following fields:

- `name`
- `business_type`
- `city`
- `what_they_need`
- `budget_inr`
- `urgency`
- `contact`

### Example 1

**Customer email:**

Hi, I'm Ravi. I own a restaurant in Salem. I need a website. My budget is Rs. 15000. I need it within two months. Contact: ravi@example.com

**Expected JSON:**

```json
{
  "name": "Ravi",
  "business_type": "Restaurant",
  "city": "Salem",
  "what_they_need": "Website",
  "budget_inr": 15000,
  "urgency": "medium",
  "contact": "ravi@example.com"
}
```

### Example 2

**Customer email:**

This is Priya from Coimbatore. I run a clothing store and need an e-commerce website. My budget is Rs. 30000. Please complete it immediately. Email: priya@example.com

**Expected JSON:**

```json
{
  "name": "Priya",
  "business_type": "Clothing store",
  "city": "Coimbatore",
  "what_they_need": "E-commerce website",
  "budget_inr": 30000,
  "urgency": "high",
  "contact": "priya@example.com"
}
```

### Instructions

1. Extract only information supported by the email.
2. Never invent missing information.
3. Use `null` for missing optional information.
4. The budget must be an integer or `null`.
5. Urgency must be `low`, `medium`, or `high`.
6. If urgency is unclear, use `medium`.
7. Return structured JSON only.

---

## 3. Evaluation Method

Both prompts were tested using the same 10 sample enquiry emails.

Each extracted lead was evaluated using seven fields:

1. Name
2. Business type
3. City
4. What they need
5. Budget
6. Urgency
7. Contact

Total comparisons per prompt:

10 emails × 7 fields = 70 comparisons.

### Evaluation Criteria

- A field is correct when it accurately represents the information in the original email.
- Capitalization and minor wording differences are accepted when the meaning is unchanged.
- Missing information must be represented as `null`.
- Incomplete descriptions that omit important requirements are counted as incorrect.
- Urgency is evaluated using the rules defined in the prompts.

### Accuracy Formula

Accuracy = (Number of correct fields / Total number of fields) × 100

---

## 4. Accuracy Results

| Metric | Prompt V1 | Prompt V2 |
|---|---:|---:|
| Number of emails | 10 | 10 |
| Total fields evaluated | 70 | 70 |
| Correct fields | [To be finalized] | [To be finalized] |
| Incorrect fields | [To be finalized] | [To be finalized] |
| Accuracy | [To be finalized]% | [To be finalized]% |

---

## 5. Comparison Between Prompt V1 and Prompt V2

| Prompt V1 – Zero-Shot | Prompt V2 – Few-Shot |
|---|---|
| Does not contain examples. | Includes two worked examples. |
| Relies entirely on written instructions. | Uses examples along with written instructions. |
| The model interprets the extraction requirements independently. | The model gets examples of the expected output structure. |
| Establishes the basic extraction rules. | Demonstrates the expected extraction style. |

---

## 6. Observations

1. Both prompts were tested on the same 10 sample emails.
2. Prompt V1 uses zero-shot prompting, while Prompt V2 uses few-shot prompting.
3. Few-shot prompting provides examples that help the model understand the expected output format.
4. Both prompts can extract structured lead information from customer enquiries.
5. Providing examples does not guarantee better accuracy.
6. Missing information should be represented as `null` instead of being guessed.
7. Pydantic validation helps ensure that the extracted output follows the expected data structure.

### Conclusion

This experiment demonstrated how zero-shot and few-shot prompting can be used for structured information extraction from customer enquiry emails.

The extracted results were validated using Pydantic and stored as JSON files. Comparing both prompts helps understand how examples can influence extraction consistency and accuracy.