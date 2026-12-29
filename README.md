# Pranachain: disease risk research

<img width="1600" height="379" alt="PranaChain logo" src="https://github.com/user-attachments/assets/618d7748-bf0c-406b-a617-6fc8fc083d3a" />

[![University of Windsor](https://img.shields.io/badge/University-of%20Windsor-003DA5)](https://www.uwindsor.ca/)

The research, data and reports behind Pranachain, a healthcare project built by a team of five at the University of Windsor in Fall 2025. The goal was to estimate the risk of kidney disease, diabetes and heart disease from health data, and to let patients control who sees their results.

The finished web app is in a separate repository: [HealthBeacon](https://github.com/IShauryaI/Pranachain-Project-Demo).

> This is a student project for learning. It does not replace a doctor.

## Results

| Model | Method | Accuracy | Finds | Tested on |
| --- | --- | --- | --- | --- |
| Kidney disease | Random Forest, Gradient Boosting and Logistic Regression voting together | 98.1% | 98.7% of cases | 8,000 held-back records made by a script |
| Diabetes | Random Forest | 92.0% | 86.6% of cases | 20,000 held-back records |

Check both in about 10 seconds:

```bash
pip install pandas scikit-learn==1.7.2 joblib
python check_results.py
```

**Real patients:** the kidney records above were made by a script, so they are easier than real life. The newer model in the HealthBeacon repository was tested on 400 real hospital patients and reached 94.5% accuracy.

**Heart disease:** the nearest neighbours model here is right 90% of the time, but only 9% of the people in the survey have heart disease, and it finds just 12% of them. The HealthBeacon repository has a better model that finds 80.6%.

## Data

| Dataset | Rows | Where it came from |
| --- | --- | --- |
| Heart survey 2020 | 319,795 | CDC survey, cleaned version from Kaggle |
| Diabetes health indicators | 253,680 | CDC survey 2015, from Kaggle |
| Diabetes dataset | 100,000 | Kaggle |
| Kidney records | 40,000 | **Made by a script**, `ML Models/Week-8-CKD/40K_creatinine_synth.py` |
| Kidney disease with stages | 4,000 | Kaggle |
| Kidney disease | 1,659 | Kaggle |
| Pima diabetes | 768 | Kaggle |
| Kidney disease patients | 400 | UCI Machine Learning Repository |

These are the datasets stored in this repository. The team worked with more during the project.

## What is inside

| Folder | What it holds |
| --- | --- |
| `Initial Datasets`, `Initial Data Exploration Report` | First look at each dataset |
| `Data Visualization` | Charts for each disease |
| `ML Models` | Kidney model, week by week |
| `Diabetes` | Diabetes notebooks and model |
| `Heart Disease Prediction` | Heart notebooks, models and a small demo |
| `BlockChain` | First version of the access record, linked with SHA-256 hashes |
| `Research` | Papers the team read |
| `Documentations`, `Final-Prototype` | Reports, slides and user manual |

## Team

<img width="1226" height="698" alt="The five members of Team R.O.B.O.T.S, Group 16" src="https://github.com/user-attachments/assets/a3f6f28a-1a82-4c98-9785-34536e6b6ffe" />

| Name | Work |
| --- | --- |
| Rithish Ashwin Suresh Kumar | Team lead, access chain, backend integration |
| Shaurya Parshad | Website design, backend, kidney model |
| Timothy Eric Dare | Diabetes model, data preparation |
| Sandeep Kapoor | Diabetes and heart models |
| Ayeshkant Mallick | Heart model, SHAP charts |

## Screenshots of the app

**Patient Dashboard**

<img width="1147" height="994" alt="Screenshot 2025-11-20 at 9 24 53 AM" src="https://github.com/user-attachments/assets/48daa245-1f88-4f59-abf9-aabdc4659bb8" />

**SHAP Explainability (CKD)**

<img width="540" height="432" alt="image" src="https://github.com/user-attachments/assets/b1e65459-29b0-409e-b7a2-2781111745b8" />

**Blockchain Access Control**

<img width="968" height="532" alt="Screenshot 2025-11-20 at 9 25 22 AM" src="https://github.com/user-attachments/assets/b6d93b5c-ae9f-4ba9-8601-3edd0d3817c7" />

**Doctor Dashboard**

<img width="1501" height="764" alt="Screenshot 2025-11-20 at 9 29 31 AM" src="https://github.com/user-attachments/assets/84b28a5a-04a8-49e6-ae16-92316a15892d" />
