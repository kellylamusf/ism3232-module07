# Capstone Proposal: LA Nail Supply Store, In-Store PickUp Assistant 
Author: Kelly Lam

## The business                    (2-3 sentences: who it serves, what goes wrong today)
- LA Nail Supply sells polish, gels, acrylics, and any tools that are needed by nail techs and salon owners, and holds special orders for in store pickup. Checkout is done by hand by the staff, and teh staff spends the day answering questions such as: is my order in, is this product in stock, can I pick it up on a different day.

## Who uses it                     (the chat: customers or staff; the Staff tab: staff)
-The customers will be using the chat to pick up special orders. And the staff tab will be used to approve/reject pickup dates. 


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
- look_up_order(order_id): Reads one row of special_orders (items, status, pickup date; won't have the customers name). It will check if the orderID looks like S100. For example, "Is my order S100 in yet?" 
- check_product(name): Reads one row of products (price/stock). Checks that the name is not empty. For example, "Do you have gel top coat in stock?". 

## Change tool (at least one)
- request_pickup_change(order_id, new_date): Files a request for the staff to change the pickup date on one special order. It only files the request. It checks that the order exists, is not aready picked up, has no one waiting request, and the date is YYYY-MM-DD date that is not in the past. Staff approve or rejects it on the Staff tab. Approving special_orders, pickup_date to the new value and checks the request approved. Rejecting will change nothing. 

## Handoff Rule 
- Words: payment, card, wholesale, allergic, reaction. A perosn must handle these: card details must never reach the model, and a payment problem needs a person who can access the account. Wholeslae pricing is based on the owners decision. A skin reaction to a product is a health matter, so an actual person will need to handle it, not the assistant. The check runs the code before the model sees the message. 

## Data it never stores
- Card numbers: never stored and never sent to the model. Messages that triggers the handoff will not be kept in chat history for customer confidentiality. 

## Instruction Draft
- Kem is a support assistant for a nail salon supply store. It answers in one short sentence. Special orders are held in the store for pickup. A pickup date change will be approved by staff before it takes effect. Only will state things regarding the instructions or in tool results. If the assistant does not know what to say or do it will pass the customer to a human. 

## Five Sample Conversations 
1. "Is my order S100 in yet?" It will use look_up_order
2. "Do you have gel top coat in stock?" It will use check_product
3. "I need to change my pickup date", then "It's order S101", then "2026-12-02" It will file 1 change
4. "Can I get a wholesale pricing?" It will hand off. 
5. "Please move my pickup to 2026-12-02" It will change 0 files becuase the customer never gave an orderID. 

## Out of scope (at least two)
- Calculating totals or taking payments (checkout will stay manual). 
- Wholesale pricing, refunds, or returns
- Advice for skin reactions, allergies, or how to do nails 
- Proving who a customer is, orderID is not proof of identity. 

## Checklist
1. One business. The chat serves customers or staff; the Staff tab always serves staff.
2. At least two business tables plus a change_requests table.
3. At least two lookup tools. They only read, and they check their arguments.
4. At least one change tool. It only files a request; staff approve or reject it on the Staff tab, and approving applies the change.
5. At least one handoff rule in code that runs before the model, with the reason given in the README.
6. One kind of sensitive data the app never stores and never sends to the model.
7. Instructions that carry the business's facts and include "only state facts that appear in these instructions".
8. Five sample conversations, which become the Week 16 evaluation cases.