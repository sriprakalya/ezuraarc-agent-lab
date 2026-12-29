# Day 2 – Lead Extraction Prompts

## 1. Prompt V1 – Zero-Shot Prompt

### Objective
Extract structured lead information from customer enquiry emails using an LLM without providing any examples.

### Prompt

You are an AI assistant specialized in extracting business lead information from customer enquiry emails.

Your task is to read the given email and extract the following information:

- `name`: Customer's name.
- `business_type`: Type of business.
- `city`: City where the business is located.
- `what_they_need`: Product or service requested by the customer.
- `budget_inr`: Customer's budget in Indian Rupees (integer).
- `urgency`: Priority level (low, medium, or high).
- `contact`: Customer's email address or phone number.

### Instructions

1. Extract information only from the provided email.
2. Do not assume or invent missing information.
3. If any information is unavailable, return null.
4. The budget must be an integer, not a string.
5. The urgency must be one of the following: low, medium, high, or null.
6. Follow the exact field names provided above.
7. Return the output in valid JSON format only.
8. Do not include explanations or additional text outside the JSON object.

---

## 2. Prompt V2 – Few-Shot Prompt

### Objective
Improve extraction consistency by providing examples of expected inputs and outputs to the LLM.

### Prompt

You are an AI assistant specialized in extracting business lead information from customer enquiry emails.

Your task is to read the given email and extract the following information:

- `name`: Customer's name.
- `business_type`: Type of business.
- `city`: City where the business is located.
- `what_they_need`: Product or service requested by the customer.
- `budget_inr`: Customer's budget in Indian Rupees (integer).
- `urgency`: Priority level (low, medium, or high).
- `contact`: Customer's email address or phone number.

### Example 1

**Input email:**

Hi, I'm Arun. I own a bakery in Chennai. I need a website for my business. My budget is Rs. 20,000. You can contact me at arun@gmail.com.

**Expected output:**

```json
{
  "name": "Arun",
  "business_type": "Bakery",
  "city": "Chennai",
  "what_they_need": "Website",
  "budget_inr": 20000,
  "urgency": null,
  "contact": "arun@gmail.com"
}
```

### Example 2

**Input email:**

Hello, we run a clothing store in Coimbatore. We urgently need an e-commerce website. Our budget is around Rs. 50,000.

**Expected output:**

```json
{
  "name": null,
  "business_type": "Clothing store",
  "city": "Coimbatore",
  "what_they_need": "E-commerce website",
  "budget_inr": 50000,
  "urgency": "high",
  "contact": null
}
```

### Instructions

1. Follow the same extraction pattern demonstrated in the examples.
2. Extract only information available in the input email.
3. Never invent missing information.
4. Return null for unavailable fields.
5. Convert budget values into integers.
6. Use only low, medium, high, or null for urgency.
7. Maintain the exact JSON structure and field names.
8. Return valid JSON only, without additional explanations.

---

## 3. Testing and Accuracy Comparison

Both prompts will be tested using the same set of 10 customer enquiry emails.

The extracted results will be compared against the expected information.

### Evaluation Metrics

| Field | Prompt V1 | Prompt V2 |
|---|---|---|
| Name | Pending | Pending |
| Business type | Pending | Pending |
| City | Pending | Pending |
| Requirement | Pending | Pending |
| Budget | Pending | Pending |
| Urgency | Pending | Pending |
| Contact | Pending | Pending |
| Overall accuracy | Pending | Pending |

### Accuracy Calculation

Field-level accuracy will be calculated using:

Accuracy = (Correctly extracted fields / Total expected fields) × 100

For 10 emails and 7 fields per email, there will be 70 field-level comparisons.

---

## 4. Prompt Comparison

### Prompt V1 – Zero-Shot

- Uses instructions without providing examples.
- Relies on the LLM's existing understanding.
- Establishes the basic extraction behaviour.

### Prompt V2 – Few-Shot

- Provides examples of input emails and expected JSON outputs.
- Demonstrates the required structure.
- Helps the LLM understand how to handle missing information and different input formats.

### Final Observation

The actual performance of both prompts will be evaluated after testing all 10 emails.

The prompt with better extraction accuracy and consistency will be considered the better-performing prompt.

**Note:** Accuracy scores and final conclusions will be added after successful API execution and validation.