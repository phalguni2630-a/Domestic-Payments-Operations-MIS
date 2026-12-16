# Domestic Payments Operations & AI-Assisted MIS Reporting

## Project Overview

An end-to-end domestic payments operations and MIS analytics project using a synthetic dataset of 100,000 transaction records covering a 90-day reporting period.

The project demonstrates transaction monitoring, data-quality validation, payment-rail performance analysis, Excel-based MIS dashboarding, operational reporting and Gemini-assisted management summary generation.

## Objectives

- Analyse domestic payment transaction performance.
- Identify data-quality and settlement-status exceptions.
- Monitor processing efficiency against illustrative targets.
- Develop an Excel-based MIS dashboard.
- Prepare management reports and an operational SOP.
- Use Gemini API to generate draft MIS summaries from verified aggregated metrics.

## Dataset

- Records: 100,000 synthetic transactions
- Reporting period: 01 September 2026 – 29 November 2026
- Payment rails: UPI, NEFT, RTGS and ACH
- All account identifiers, transaction records and results are simulated.

## Technology Stack

- Microsoft Excel: Data profiling, validation, PivotTables, formulas, charts and MIS dashboard.
- Microsoft Word: Management MIS report and operational SOP.
- Microsoft PowerPoint: Management review presentation.
- Python: Gemini API integration and automated MIS summary generation.
- Google Gemini API: AI-assisted MIS summary generation.

## Project Structure

- `data/`: Synthetic transaction dataset and data dictionary.
- `excel/`: Excel workbook containing data profiling, validation and MIS dashboard.
- `reports/`: Management MIS report, SOP and PowerPoint presentation.
- `ai_integration/`: Gemini API script, aggregated MIS metrics and generated summary.
- `testing/`: Integration testing and validation log.

## Key Results

- Total transaction records: 100,000
- Success rate: 95.90%
- Failed and returned rate: 2.11%
- Pending transactions: 1,983
- Processing target breaches: 222
- Invalid processing durations: 40
- Duplicate transaction ID rows: 496

## Gemini Integration

The Python integration reads verified aggregated MIS metrics from a JSON file and sends them to the Gemini API to generate a draft management summary.

Generated summaries are reviewed by a human before use. Transaction-level identifiers and account information are not sent to the API.

## Project Deliverables

1. Excel operations and MIS dashboard.
2. Management MIS report and operational SOP.
3. Management review presentation.
4. Gemini-generated MIS summary with documented human review.
5. Testing log and project documentation.

## Limitations

- The dataset is entirely synthetic.
- Processing targets are illustrative and are not official banking SLAs.
- No live banking systems, payment networks or customer records are connected.
- The project does not execute payments or perform actual bank reconciliation.
- AI-generated recommendations require human validation.

## Responsible AI

Gemini is used as an assisting tool for summarisation, not as an authority for transaction decisions, payment approvals or root-cause determination.

All generated content is subject to human review and verification against source metrics.


## MIS Dashboard Preview

The dashboard provides a consolidated view of transaction performance, payment-rail success rates, daily transaction trends and key operational indicators.

![Domestic Payments MIS Dashboard](assets/mis_dashboard.png)
