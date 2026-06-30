# AI Candidate Ranking System

## Team

**BORNTOTECH**

---

# Overview

This project was developed for the **DREDROB Data & AI Challenge**.

The objective is to rank candidate profiles based on their suitability for AI/ML roles and generate the **Top 100 candidates** in the required submission format.

The solution processes a large JSONL dataset, evaluates each candidate using a weighted scoring algorithm, ranks all candidates, and generates a validated submission CSV.

---

# Project Structure

```
DRedrob-Hackathon/
│
├── output/
│   └── BORNTOTECH.csv
│
├── rank.py
├── scorer.py
├── reasoning.py
├── requirements.txt
├── README.md
├── sample_submission.csv
├── validate_submission.py
├── submission_metadata_template.yaml
├── .gitignore
```

---

# Features

- Reads candidate data from JSONL format.
- Processes 100,000 candidate profiles efficiently.
- Scores candidates using multiple profile attributes.
- Generates a ranked list of all candidates.
- Selects the Top 100 candidates.
- Generates reasoning for each shortlisted candidate.
- Produces a submission CSV compatible with the official validator.

---

# Scoring Methodology

Each candidate is evaluated using multiple weighted factors, including:

- Years of Experience
- AI/ML Skills
- Technical Skills
- Career History
- GitHub Activity
- Interview Completion Rate
- Offer Acceptance Rate
- Profile Completeness
- Open-to-Work Status

Candidates receive a weighted score based on these attributes and are ranked in descending order.

---

# Technologies Used

- Python 3.13
- Pandas
- NumPy
- RapidFuzz
- Scikit-learn
- tqdm

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/DRedrob-Hackathon.git
cd DRedrob-Hackathon
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

### Windows

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Generate the ranked submission:

```bash
python rank.py
```

Validate the generated submission:

```bash
python validate_submission.py output/BORNTOTECH.csv
```

---

# Output

The generated submission is saved as:

```
output/BORNTOTECH.csv
```

The submission has been verified using the official validation script.

---

# Dataset

The dataset (`candidates.jsonl`) used in this project was provided by the organizers of the **DREDROB Data & AI Challenge**.

Due to its large size (approximately **465 MB**) and competition guidelines, it is **not included** in this repository.

To run this project:

1. Download the dataset from the official challenge resources.
2. Place `candidates.jsonl` in the project root directory.
3. Run:

```bash
python rank.py
```

---

# Future Improvements

Possible enhancements include:

- Semantic skill matching using embeddings
- Learning-to-Rank models
- Transformer-based candidate representations
- Recruiter preference modeling
- Dynamic feature weighting
- Explainable AI (XAI) for ranking decisions

---

# License

This project was developed solely for the **DREDROB Data & AI Challenge**.

The dataset belongs to the competition organizers and is **not redistributed** in this repository.

---

# Team

**BORNTOTECH**

Developed for the **DREDROB Data & AI Challenge**.