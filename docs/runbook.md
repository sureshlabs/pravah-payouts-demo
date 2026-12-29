# Payout runbook

## Morning payout file

1. Settlement runs for all transactions dated the previous business day.
2. One payout row is produced per merchant, with the net amount after MDR and GST.
3. The payout file is generated and sent to the partner bank.

## If a payout file is rejected

1. Check the bank's rejection reason against the row it names.
2. Fix the merchant's bank details if they are wrong.
3. Regenerate the file for the affected merchants only.
