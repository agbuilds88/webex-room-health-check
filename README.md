# Webex Room Health Check

A Python tool that checks the status of Webex room devices, flags rooms that need attention, and saves a dated CSV report.

Built to automate the daily "morning room check" that AV/UC teams usually do by hand.

## What it does

- Reads a list of Webex room devices
- Marks each room as **OK** or **FAIL** based on its connection status
- Prints a summary of how many rooms need attention
- Saves a timestamped CSV report in the `reports/` folder

## Example output

```
Webex Room Health Check
----------------------------------------
[OK  ] NYC-10A-Boardroom - connected
[FAIL] NYC-10B-Huddle - disconnected
[FAIL] NYC-12A-Training - connected_with_issues
[OK  ] NJ-02C-Desk - connected

Report saved: health_report_2026-11-30_19-20.csv
Summary: 2 of 4 rooms need attention
```

## How to run

1. Install Python 3
2. Clone this repo
3. Run:

```
python health_check.py
```

## Project structure

```
Data/sample_devices.json   Sample device data (same format as the Webex Devices API)
health_check.py            Main script
reports/                   Generated CSV reports (not uploaded to GitHub)
```

## Note on data

This version uses **sample data** shaped like the Webex `/devices` API response. No real company or device data is included.

## Skills used

Python · JSON · CSV · file handling · Git & GitHub

## Next steps

- [ ] Connect to the live Webex API using a sandbox account
- [ ] Email or post the report automatically
- [ ] Run on a schedule each morning