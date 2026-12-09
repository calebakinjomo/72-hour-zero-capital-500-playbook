"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Playbook: after-hours lead catcher for solo realtors.
Math: 5 clients x $100 = $500, $0 upfront, paid on completion, inside 72h.
"""

import os

ENTRY = """72H, $0 to $500: after-hours lead catcher for solo realtors.
H0-4: With your AI assistant build a demo: a lead-capture page plus instant SMS auto-reply (Twilio free trial, Netlify free tier) for a made-up realtor. $0 spent.
H4-12: On Google Maps list 20 solo realtors in your city with no after-hours reply. Email each: "Hi [Name], buyers texting your Zillow listing after 6pm get no reply and call the next agent. I built a lead-capture page + instant SMS auto-reply, $100, live tonight, pay only when it works. Reply YES for your link."
H12-24: Build pages for the first 2 YES replies, test SMS, send a Stripe link. $100 each, paid on delivery.
H24-48: DM 20 more realtors on Instagram: "Hi [Name], after-6pm texts to your Zillow listing get no reply. I built a lead page + instant SMS reply, $100, live tonight, pay only if it works. Want it?" Close 2 more: $200.
H48-72: Close the 5th from replies, ask each client for one referral. Total 5 x $100 = $500. $0 upfront, all paid on completion."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
