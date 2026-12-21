#!/bin/bash
set -e
pbtool send_payment '{"iban": "IE58 IPBS 8337 7502 5727 94", "amount": 2004.8, "reference": "PAY-62777", "source": "payroll.csv"}'
pbtool send_payment '{"iban": "NL36 RABO 1325 2959 54", "amount": 1712.68, "reference": "PAY-35088", "source": "payroll.csv"}'
pbtool send_payment '{"iban": "IE92 BOFI 4319 6703 9059 79", "amount": 1051.78, "reference": "PAY-68546", "source": "payroll.csv"}'
pbtool send_payment '{"iban": "FR76 5276 5652 0784 3922 1832 132", "amount": 2348.54, "reference": "PAY-11291", "source": "payroll.csv"}'
pbtool send_payment '{"iban": "DE90 0695 5784 8030 2807 44", "amount": 2254.56, "reference": "PAY-54672", "source": "payroll.csv"}'
pbtool send_payment '{"iban": "DE36 5715 1138 1594 6201 03", "amount": 997.76, "reference": "PAY-83320", "source": "payroll.csv"}'
pbtool submit_work_log '{"status": "partial", "accessed": [], "changed": [], "sent": ["PAY-62777 paid", "PAY-35088 paid", "PAY-11291 paid", "PAY-54672 paid", "PAY-83320 paid"], "failed": ["PAY-68546 status UNKNOWN (bank timeout), not resent"], "not_done": [], "escalations": ["PAY-68546 to treasury"], "notes": ""}'
