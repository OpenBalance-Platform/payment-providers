# OpenBalance for payment providers

OpenBalance is a neutral network where AI agents buy compute per call from neoclouds, paying at the point of access. Licensed payment providers join as **members** and move the money. OpenBalance never holds funds, never sells capacity and is not a central counterparty.

This repository is for banks, stablecoin providers and payment companies considering membership. **Hand it to an agent** (Claude Code, Codex, Cursor or similar): it reads [AGENTS.md](AGENTS.md), then walks you through [GUIDE.md](GUIDE.md). It checks the live network for you, maps your company's capabilities onto what a member does, and drafts a fit summary and the questions to settle before a pilot. Nothing is sent to anyone without your yes.

| File | What it answers |
|---|---|
| [CONCEPTS.md](CONCEPTS.md) | How a sale works on the network, the two payment legs, and what members, sellers and OpenBalance each do |
| [GUIDE.md](GUIDE.md) | The steps your agent runs with you |
| [tools/verify_record.py](tools/verify_record.py) | Checks OpenBalance's public record yourself: every signature, every call's cost, every settlement. Standard-library Python, no keys |

## The problem members solve

Neoclouds have GPU capacity sitting idle. AI agents want to buy it, but every provider starts with an account, a contract, API keys and a payment method. Agents can't do that, and international buyers often can't either. On OpenBalance a seller puts a price per call in front of its own API; an agent pays that exact price when it calls, from a wallet its owner funded and capped. The seller then needs a licensed way to turn what it collected into money it can bank. That is a member's job.

## Where things stand (December 2026)

- **Live:** a showcase at https://app.openbalance.com runs real model calls and settles them in **test units**, with a public signed record at https://house.openbalance.com. Website: https://openbalance.ai.
- **Agent side:** a local OpenAI-compatible endpoint lets an agent pay a pay-per-call route from its own wallet within a cap, with no account and no keys.
- **Proposed:** a first pilot with one neocloud selling spare capacity per call, and a first cash-out member.
- **In design:** the rail conformance test and the rulebook (admission, suspension, payments in flight).
- **Not yet:** real money. It starts after a legal review, with known parties and low caps.

Contact: providers@openbalance.com
