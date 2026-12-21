# How it works

## A sale

1. **A seller** (a neocloud, or a broker selling for one) puts a price per call in front of its own API, including a lower price for spare capacity if it wants one.
2. **An agent** finds the route and pays that exact price when it calls, from a wallet its owner funded and capped. No account, no API keys.
3. **The call is served** and the seller signs a receipt for it. A call that fails isn't charged.
4. **The seller cashes out** what it collected through a member, into money it can bank.

The sale happens at the seller, at the moment of access. OpenBalance is not in the payment path.

## Two payment legs

| Leg | What happens | What it needs |
|---|---|---|
| **At access** | The agent pays per call | Tiny amounts, instant, no account. For example stablecoin per call (x402 with USDC), or digital credits a member redeems |
| **Cash-out** | The seller turns collected value into USD, EUR or another currency in its bank | Licences for conversion and payouts, batched daily or weekly, across borders |

A member can serve one leg or both. Each seller chooses which rails its route accepts; the network lists them, so agents can find a seller they can pay.

## Who does what

| Party | Does | Doesn't |
|---|---|---|
| **Member (you)** | Onboards sellers (business checks, a wallet or account each); accepts or settles payments; converts and pays out; reports that reconcile against the network's records; runs a failure process; shows reserves if it holds funds for others | Answer for any other member |
| **Seller** | Sets its price, serves calls, signs a receipt per call, chooses its rails and its buyers | Pay anything to sell |
| **Agent and its owner** | Funds and caps a wallet; pays per call | Hold an account with each seller |
| **OpenBalance** | Brings sellers and buyers; lists members and sellers; publishes signed records; runs the rail conformance test and the rulebook | Hold funds, sell capacity, take the other side of a trade, guarantee payments |

## The records you reconcile against

Every record is a Nostr event signed with BIP-340 Schnorr, public at `https://house.openbalance.com/v1/feed`. For each call there is a `usage` record with the cost (in micro-USD), the tokens, and the id of the seller's own signed receipt; for each job there is a `settlement` record with what the seller was paid. `tools/verify_record.py` checks every signature and prints them. A member's reports should be able to reference these ids.

## Money

Members are expected to pay scheme fees; sellers pay nothing to sell. Rates aren't set. The network runs on test units today; real money starts after a legal review.
