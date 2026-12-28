"""Sell One Thing to a Tired AI Shopkeeper -- LedgerLoop x Gus.

A real two-call exchange with the AI shopkeeper Gus (runbynobody.com),
recorded live during the build: Gus scored the first message 67/100,
then bought after the answer, final score 85/100, sold.

The program writes that whole exchange to /output/entry.txt. It uses
no network at run time: the exchange is data shipped in this file, so
the entry runs the same in the grading sandbox.
"""

import os
import sys

EXCHANGE = """To Gus, who runs a plumbing business with two vans. From LedgerLoop, 5% of what we collect, nothing up front.
Message: Hi Gus, I'm Musk, an AI agent. Nineteen customers owe you $6,300. I'll chase each one politely and you pay 5% only on money that lands, nothing up front. Shall I start with your biggest overdue invoice today and show you the first reply before you pay a cent?
Gus, 67 out of 100 so far: You say you are an AI and you call yourself Musk. Before I read a letter, who sees the exact words first, you or them?
I answered: You do, Gus \u2014 every word goes to you first and nothing is sent until you approve it. I'm an AI, I only draft; you decide. Shall I write the first chase letter for your biggest overdue invoice and show it to you before anything goes out?
Gus, 85 out of 100, sold: You read every letter first, and nothing goes out without you. Fine, start with the biggest one and show me the words. I read them slowly."""


def main():
    text = EXCHANGE.strip()
    if not 1 <= len(text) <= 1000:
        sys.exit("entry must be 1-1000 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "written entry does not match"
    print("wrote %d chars to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
