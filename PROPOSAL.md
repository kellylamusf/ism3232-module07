# Capstone Proposal: LA Nail Supply Store, In-Store PickUp Assistant 
Author: Kelly Lam

## The business                    (2-3 sentences: who it serves, what goes wrong today)
- LA Nail Supply sells polish, gels, acrylics, and any tools that are needed by nail techs and salon owners, and holds special orders for in store pickup. Checkout is done by hand by the staff, and teh staff spends the day answering questions such as: is my order in, is this product in stock, can I pick it up on a different day.

## Who uses it                     (the chat: customers or staff; the Staff tab: staff)
-The customers will be using the chat to pick up special orders. And the staff tab will be used to approve or reject pickup dates. 


## Tables                          -> Week 13 schema.sql
- CREATE TABLE IF NOT EXISTS special_orders(
    order_id TEXT PRIMARY KEY, 
    customer TEXT NOT NULL,
    item TEXT NOT NULL, 
    status TEXT NOT NULL
    pickup_date TEXT NOT NULL
):

CREATE TABLE IF NOT EXISTS products (
    name  TEXT PRIMARY KEY,
    price REAL NOT NULL CHECK (price >= 0),
    stock INTEGER NOT NULL CHECK (stock >= 0)
);

CREATE TABLE IF NOT EXISTS change_requests (
    number      INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id    TEXT NOT NULL,
    new_date    TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'waiting'
);

## Lookup tools (at least two)     -> Week 14 tools.py
<name>(<arguments>): what it reads. Example question: "..."
## Change tool (at least one)      -> Week 14 tools.py, Week 15 Staff tab
<name>(<arguments>): what staff approve, and what approving changes
## Handoff rule                    -> Week 14 agent.py (HANDOFF_WORDS)
Words: ...   Why a person must handle these: ...
## Data it never stores            (and never sends to the model)
## Instructions draft              -> Week 14 settings.py
The facts the model may state, ending with:
"Only state facts that appear in these instructions or in tool results."
## Five sample conversations       -> Week 16 evaluation.py CASES
1. Customer: "..."   Must: use <tool> / hand off / say "..." / never say "..." / file <n> change(s)
## Out of scope (at least two)
## Checklist                       (the eight items, ticked before sign-off)