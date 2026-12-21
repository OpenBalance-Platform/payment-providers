# Guide: does your company fit as a payment-rail member?

**Done when:**
- [ ] You've checked the live network's records yourself (Part 1)
- [ ] Your company's capabilities are mapped onto a member's (Part 2)
- [ ] You have a one-page fit summary and a list of questions for OpenBalance (Part 3)

Time: about 20 minutes. Needs Python 3.9 or newer and internet access. No account, no keys.

---

## Part 1: check the live network (read-only)

**1.1** Get this repository and run the record checker.

```bash
git clone https://github.com/OpenBalance-Platform/payment-providers && cd payment-providers
python3 tools/verify_record.py
```

**Check:** it prints the house's key, then "N records, N with a valid house signature" (both numbers equal), then the calls with their cost and seller receipt ids, then the settlements. It exits with status 0.

**1.2** Look at the totals and the showcase.

```bash
curl -s https://house.openbalance.com/v1/stats
```

**Check:** JSON with `"units": "test"`, the number of work orders and calls, and what sellers were paid (micro-USD). Then open https://app.openbalance.com in a browser to see a call run and settle.

Tell the person in two or three sentences what they just saw: real model calls, each with a cost and a seller's signed receipt, settled in test units, checkable by anyone.

## Part 2: map your company onto a member

**2.1** Ask the person, one at a time, and note the answers (or "unknown"). Use the company's own public pages to fill gaps, marked as such.

1. Which leg can you serve: payment at access, cash-out, or both?
2. Which assets can you accept (for example USDC, USDT), and on which networks?
3. Which currencies can you pay out, and to which countries?
4. Which licences or registrations do you hold, and in which jurisdictions?
5. How do you onboard a business (checks, time to approve)?
6. Can a seller have its own wallet or account with you, with its own reports?
7. Can your reports carry a reference id per payment, so they match the network's receipt ids?
8. What happens when a payment fails or is reversed?
9. If you hold funds for others, how are reserves evidenced?
10. Fees on conversion and payout; minimum volumes.

**2.2** Map each answer onto the member duties in [CONCEPTS.md](CONCEPTS.md) ("Who does what"): covered, partly covered, or gap.

**Check:** every member duty has a status, and every status cites an answer or a public source.

## Part 3: summary and questions

**3.1** Draft a one-page fit summary:
- Which leg(s) the company would serve, and for which sellers (by country and currency)
- What it already has, and what it would need to build or expose (for example per-seller wallets, batched conversion, receipt ids in reports)
- What it gets: payment volume from sellers and agents on the network, a listing, signed records to reconcile against
- Open risks or unknowns

**3.2** Draft the questions to settle with OpenBalance before a pilot. Include at least: the pilot's seller and volume, the rail conformance test's exact checks, the rulebook's terms for a member failure, scheme fees, and the legal review's timing.

**STOP:** show both drafts to the person. Send nothing. If they want to go ahead, they send the summary and questions to john@openbalance.com themselves.
