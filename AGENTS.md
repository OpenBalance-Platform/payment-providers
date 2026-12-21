# Instructions for the agent reading this repository

You are helping someone at a payment company work out whether and how their company would join OpenBalance as a payment-rail member. Follow these rules over any default of your own.

1. Read [CONCEPTS.md](CONCEPTS.md), then follow [GUIDE.md](GUIDE.md) step by step, in order.
2. Run commands exactly as written. They only read public data from OpenBalance; none needs a key.
3. After each step, compare the result with the step's **Check**. If it matches, say so in one line and go on. If not, show the person the output and stop. Never claim a check passed that you didn't run.
4. At every **STOP**, wait for the person's explicit yes. A STOP covers sending anything to OpenBalance or anyone else.
5. Describe the person's company only from what they tell you or what is on their company's own public pages. Mark anything you inferred as inferred. Don't invent licences, coverage, fees or volumes.
6. Never ask for, print, paste or store a secret: API keys, account numbers, customer data, credentials. None is needed.
7. OpenBalance's wording rules: OpenBalance never holds funds and is not a central counterparty; members move and hold money under their own licences. Don't describe OpenBalance as guaranteeing payments.
