# Risk method

Draft, 2026-12-19. Meets ISO/IEC 27001:2022 6.1.2 at the size we are now:
one founder, AI agents, no customers yet.

## Scales

| Score | Likelihood (next 12 months) | Impact |
| :- | :- | :- |
| 1 | Rare: would need a targeted attacker and luck | Negligible: no data or trust lost |
| 2 | Unlikely | Minor: fixable in a day, nothing leaves our boundary |
| 3 | Possible | Moderate: our own data or keys exposed, or a week lost |
| 4 | Likely | Major: customer data or signing keys exposed |
| 5 | Almost certain | Severe: the product's promise is broken in public |

Rating = likelihood × impact. 1-4 low, 5-9 medium, 10-15 high, 16-25 critical.

## Rules

1. Every risk has an owner, a treatment (`mitigate`, `accept`, `avoid` or `transfer`) and a review date at most 90 days ahead.
2. Only the founder accepts a risk, and only by a commit signed with a root key. High or critical risks cannot be accepted for more than 30 days.
3. Accepting a risk never turns a control into a pass. Cyber Essentials has no acceptance route at all.
4. Product design risks live in the sensor threat model. A product risk rated high or above is also copied here.
5. No raw evidence in this repository: no user names, IP addresses, ports, serial numbers or screenshots with personal data. Summarise, and keep the raw file private.
