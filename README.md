# Chris Donahue - Kensei Task

## Overview

This repository contains a complete Kensei evaluation task built around the persona **Chris Donahue**, a second-year electrician apprentice preparing for the final month of work before the public debut of a multi-year vehicle restoration project at the Desert Car Classic on October 25, 2026.

The task focuses on document processing, timeline reconciliation, payment verification, shipping validation, project tracking, and evidence-based reasoning across multiple document types.

## Repository Structure

```text
.
├── data/
├── mock-data/
├── persona/
├── prompt.txt
├── task.yaml
├── rubric.json
├── gtfa.md
├── test_outputs.py
└── test_weights.json
```

## Task Category

* Category: Operations & QA
* Subcategory: Document Processing

## Objective

Review the provided records and determine:

* Payment status of vendor obligations
* Upholstery project progress
* Shipping and delivery outcomes
* Apprenticeship commitments
* Family obligations
* Outstanding project requirements
* Readiness for the Desert Car Classic

The solution must be based only on documented evidence and should reconcile conflicting information when necessary.

## Dataset

The dataset contains 25 files across multiple formats:

* PDF
* XLSX
* DOCX
* CSV
* PNG

These files include:

* Vendor invoices
* Upholstery quotes
* Shipping records
* Delivery confirmations
* Budget reports
* Calendar events
* Email communications
* Project tracking documents
* Family scheduling records

## Evaluation Components

### GTFA

The ground truth answer is provided in:

```text
gtfa.md
```

### Rubric

Evaluation criteria are defined in:

```text
rubric.json
```

### Tests

Automated validation is provided through:

```text
test_outputs.py
```

### Weights

Scoring weights are configured in:

```text
test_weights.json
```

## Mock Data

Mock APIs are provided to simulate supporting systems:

* gmail-api
* google-calendar-api
* plaid-api
* fedex-api
* airtable-api

These APIs support evidence retrieval and cross-document reasoning tasks.

## Success Criteria

A successful solution should:

* Correctly identify active and superseded records
* Verify payment status accurately
* Resolve conflicting delivery information
* Identify confirmed appointments and commitments
* Track outstanding obligations
* Produce evidence-based conclusions
* Avoid unsupported assumptions and hallucinated facts

## Persona

Chris Donahue is a second-year electrician apprentice managing a complex vehicle restoration project while balancing apprenticeship responsibilities, family commitments, vendor coordination, and project deadlines.

## License

Educational and evaluation use only.
