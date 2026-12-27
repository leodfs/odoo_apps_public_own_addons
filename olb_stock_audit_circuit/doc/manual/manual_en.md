---
title: Stock Audit Circuit
subtitle: The foundation of the stock side of the closing audit: the inventory method of each company and its stock circuits (purchases against the change in stock), measured one by one, explained by cause and taken down to their documents.
edition: Community and Enterprise
---

## Introduction

In a chart of accounts that books purchases and the change in stock to separate accounts, every purchase of goods is written twice: once as what was bought (*Purchases*) and once as the change it made to the stock (*Change in stock*, against the stock account). When everything that came in has its bill, and everything billed came in, the two legs add up to nothing. What is left at the close is the question the accountant has to answer: a bill still missing, goods billed and not received, a count posted to the wrong account, freight that was never capitalised, an entry typed by hand.

The figure on its own explains nothing. This module turns it into a list of causes, one circuit at a time, each one with the check that fixes it, and takes it down to the documents: the order lines received and not billed and billed and not received, the stock entries that hit a purchase account and the entries by hand. For the first two it prepares the closing adjustment; for the third, the reclassification. It also asks each company, once, whether it keeps a perpetual or a periodic inventory, so that no check raises the whole of the purchases as a difference where that is normal.

It is the free base of the stock checks of the closing audit (Account Audit Engine). The inventory checks (ST-02 and ST-03) come with **Stock Audit Inventory**, which is sold separately, installs by itself on top of it and has its own manual.

### What you get

| Feature | What it does |
|---|---|
| Inventory method | Perpetual or periodic, company by company, in the **Closing Audit** block of the settings. A periodic company reports the circuit checks as *Does not apply* instead of raising its purchases. |
| Stock circuits | The purchases, change in stock, costs linked to the purchase and stock accounts that belong together, declared once per company through account roles. A branch uses the circuits of its parent company. |
| ST-01 Stock circuit residue | What was bought against the change it made to the stock, circuit by circuit, at the closing date, explained to the cent by cause. Critical; it moves the open difference of the run. |
| ST-10 Stock circuit documents | The residue taken down to its documents: order lines received and not billed, billed and not received, stock entries posted to the purchases and entries by hand. It does not move the open difference. |
| Closing adjustments | For the order lines, a draft entry dated on the closing date and its reversal on the first day of the next month. |
| Reclassification | For the stock entries posted to the purchases, a draft entry that moves them to the change in stock, without reversal. |
| When it does not apply | Companies with Odoo's automated valuation and no circuit, periodic companies and companies that never moved stock get *Does not apply* with the reason; an unanswered question gets *Could not be evaluated*. |

### Who it is for

Accountants who close the month on a chart that keeps purchases and the change in stock apart (a Peruvian-style chart, or any chart with a 60/61 pair) and have to explain what is left between them; controllers who review the close; and, through the breakdown of each finding, the purchasing and warehouse teams that fix the documents.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 18.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Inventory with stock valuation (`stock_account`) |
| Own modules it needs | Account Audit Engine |
| Installed by itself with | Account Audit Engine and the stock valuation |
| Complemented by | Stock Audit Inventory (inventory checks), Purchase Audit Checks (PU-01, PU-02), MRP Audit Checks |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

### Installation

Odoo Apps does not download it with the modules it needs: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself the moment the last of Account Audit Engine and the stock valuation is installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to the modules it needs, and restart the Odoo server.</li>
<li>If those modules were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Stock Audit Circuit</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

The installation adds the checks ST-01 and ST-10 to the **Inventory** branch of the audit, the reference *IAS2-11*, two account roles (**Stock to be received** and **Bills to be received**), the menu **Stock circuits** and two settings. It creates no circuit and changes no data: until each company answers the inventory method, the circuit checks report *Could not be evaluated*.

### Rights

| Group | Circuits | Settings |
|---|---|---|
| Auditor (closing audit) | Reads them | — |
| Accounting administrator | Creates, changes and deletes them | Inventory method |
| Inventory administrator | Creates, changes and deletes them | — |

Each user sees the circuits of the companies they are allowed into. The run reads the circuits of a branch's parent company even when the auditor has no access to it.

## Configuration

Everything is set by an accounting manager, company by company, in three places: the settings, the account roles and the circuits.

### 1. The inventory method

<span class="menu">Accounting › Configuration › Settings</span>, block **Closing Audit**.

![The Closing Audit block of the settings of Summit Outdoor Co.: Audit this company ticked, Inventory method set to perpetual and the Stock circuits setting with its Declare the circuits link (the last two highlighted), and Account roles with Map the roles and Fill automatically.](images/en/01_settings.png)

| Field | What it decides | Recommended value |
|---|---|---|
| Inventory method | **Perpetual: every purchase changes the stock** — Odoo values the goods as they move and the circuit checks run. **Periodic: the stock is only counted at the close** — what is bought goes to the expense, so the circuit checks report *Does not apply*. Empty: the circuit checks report *Could not be evaluated*. | Perpetual in a company with automated valuation; periodic only if the stock is settled by a count at the close. |
| Stock circuits | **Declare the circuits** opens the list of circuits. Shown only when the method is perpetual. | — |

**Audit this company** and **Account roles** (with *Map the roles* and *Fill automatically*), shown in the same block, belong to the engine.

### 2. The account roles of the circuit

A circuit does not name accounts: it names **account roles**, which each company maps to its accounts. That keeps one definition valid for several companies and charts.

<ol class="steps">
<li>In <span class="menu">Accounting › Review › Closing Audit › Configuration › Account roles</span>, create the roles of the circuit, for example <em>Purchases of merchandise</em>, <em>Change in merchandise</em>, <em>Freight and customs of merchandise</em> and <em>Merchandise in stock</em> (the catalogue of roles is for accounting managers).</li>
<li>In <span class="menu">Configuration › Account roles by company</span>, map each role to the accounts of the company.</li>
<li>Map also the two roles the module brings: <strong>Stock to be received</strong> (an asset account for goods billed and not received) and <strong>Bills to be received</strong> (a payable account for goods received and not billed). Without them, ST-10 explains the order lines but cannot prepare their closing adjustment, and says which role is missing.</li>
</ol>

![Account roles by company of Summit Outdoor Stores LLC: the four roles of the merchandise circuit (601100, 611100, 609100, 120100) and the two roles of the closing adjustments (121100 Products to receive, 211100 Bills to receive), all mapped by hand.](images/en/02_roles.png)

### 3. The stock circuits

<span class="menu">Closing Audit › Configuration › Stock circuits</span>, or **Declare the circuits** in the settings. The list is grouped by company and can be reordered by dragging.

![The list of stock circuits, grouped by company: Summit Outdoor Stores LLC has one circuit, Merchandise.](images/en/03_circuits.png)

| Field | What it decides | Recommended value |
|---|---|---|
| Name | How the circuit is named in the findings (*Merchandise: …*). Unique per company. | What the circuit holds: *Merchandise*, *Raw materials*, *Packaging*. |
| Purchases | The role whose accounts receive what was bought. Required. | The purchase accounts of that kind of goods (60x). |
| Change in Stock | The role whose accounts receive the change the purchase made to the stock. Required, and different from Purchases. | The change in stock accounts (61x). |
| Costs Linked to the Purchase | Freight, customs and agency that belong to the cost of the goods. They are part of the circuit: what was not capitalised stays in the residue. | The linked-cost accounts (609x), if you use them. |
| Stock | The balance sheet accounts the goods end up in. Not part of the residue; shown so the finding can be read against the balance. | The stock accounts (20x). |
| Company | The company of the circuit. A branch uses the circuits of its parent and is measured on its own entries. | — |
| Sequence | Order of the circuits in the list and the findings. | — |
| Note | Free text under the circuit. | Why the circuit exists, who keeps it. |
| Active | Archived circuits are not measured. | — |

![The circuit Merchandise of Summit Outdoor Stores LLC: Purchases of merchandise, Change in merchandise, Freight and customs of merchandise and Merchandise in stock, with its note.](images/en/04_circuit_form.png)

A shop has one circuit; a company that manufactures has one for raw materials, one for supplies and one for packaging. Adding them together gives a figure with no accounting meaning, so each one is measured on its own and raises its own finding.

!!! note "Odoo's standard valuation needs no circuit"
    With Odoo's automated valuation and a chart that has no purchases / change in stock pair, receipts and bills go through the stock interim accounts and there is no pair to reconcile. Then ST-01 and ST-10 report *Does not apply* and say why; PU-01 and PU-02 (Purchase Audit Checks) cover the pending receipts and bills. Declare circuits only where your chart books purchases and the change in stock apart.

### Errors the configuration can raise

| Message | Why | How to fix it |
|---|---|---|
| *A company cannot declare the same circuit twice.* | Two circuits of the same company with the same name. | Rename one or archive it. |
| *The purchase and the change in stock cannot be the same role: the residue would always be zero.* | Purchases and Change in Stock point to the same role. | Choose two different roles. |

## Using it step by step

The checks run with every audit run, like the ledger checks; the engine manual explains runs, findings and their actions in general. This section shows what is particular to ST-01 and ST-10.

### Run the audit

<ol class="steps">
<li>Open <span class="menu">Accounting › Review › Closing Audit › Audit runs</span> and create a run for the company and the period (or open the run of the month).</li>
<li>Click <strong>Run</strong>. The <strong>Coverage</strong> tab gets one row per check: ST-01 and ST-10 are <em>Findings raised</em>, <em>Clean</em>, <em>Does not apply</em> or <em>Could not be evaluated</em>, with the reason.</li>
<li>Open <strong>Open findings</strong> and work ST-01 first: its breakdown says which cause weighs most. Then ST-10, which shows the same residue document by document.</li>
</ol>

![The run of Summit Outdoor Stores LLC for 2026-12-01 to 2026-12-13: an open difference of $ -1,210.00 (ST-01 and ST-03), 8 open findings, 1 critical, and the next step of the close.](images/en/06_run.png)

![The coverage of that run: ST-01 Stock circuit residue found $ -1,066.00 (1 finding), ST-10 Stock circuit documents $ -1,156.00 (4 findings); the inventory checks of the same company are clean except ST-03.](images/en/07_coverage_circuit.png)

### ST-01 Stock circuit residue

For each circuit, the balance at the closing date of its purchase, change in stock and linked-cost accounts, cut by cause. In Odoo 18 the receipt and the bill each post their entry on their own date, so a receipt without its bill, or a bill without its receipt, stays in the residue until the other document arrives. The residue is the sum of the three legs; each breakdown line is a cause, with the account it hit and its amount, from the largest:

| Cause | What it means | Fixed in |
|---|---|---|
| Receipts with a purchase order against their bills: price, rate or quantity | A receipt and its bill differ, or one of them is missing. The price difference Odoo posts when the bill arrives belongs here too. | PU-01, PU-02 |
| Vendor receipts without a purchase order | No bill will ever match them. | The receipt |
| Bill lines that are not goods: discounts, services | Discounts, rebates and services billed to a purchase account. | C3: the account of the bill line |
| Linked costs not capitalised | Freight, customs or agency still in the linked-cost accounts. | A5: capitalise them (landed costs) |
| Landed costs outside the linked costs | Landed costs posted outside the linked-cost role. | A3 |
| Count results posted to the change in stock | Inventory adjustments whose counterpart is a circuit account. | ST-03 |
| Customer returns and deliveries | Stock moves to or from customers that hit the circuit. | The account of the category |
| Moves through inventory, production or transit locations | Other stock moves that hit the circuit. | The account of the location |
| Value rewritten by hand | A revaluation of the stock (a new cost or value typed by hand) whose entry hit the circuit. | Confirm the revaluation |
| Reclassifications prepared by the audit (ST-10) | The reclassification of ST-10, once posted. | — |
| Journal entries by hand | Miscellaneous entries without a bill or stock move. | Accounting decides |
| Other entries | Anything else. | — |

The closing entries of Accounting that reverse on the first day of the next month, and the closing adjustments of the audit itself, are not measured. Journals excluded from the check are honoured. When the change in stock barely moves against the purchases (less than a tenth), the finding says so: the circuit is probably not being kept and the figure is not a defect.

The text of the finding ends with the **reconciliation by document**: the residue equals the stock entries in the purchases, plus the order lines received and not billed and billed and not received, plus the entries by hand and the other causes, and *not explained* should read 0.00.

![ST-01 for the circuit Merchandise: $ -326.00 bought against $ -980.00 of change in stock leaves $ -1,066.00 at 12/13/2026, explained by 5 causes; verdict Fix the operation, and What happened? shows the reconciliation by document with 0.00 not explained.](images/en/08_residue.png)

![The figure and breakdown of that finding: amount $ -1,066.00, base $ 326.00, severity Critical; Receipts with a purchase order against their bills $ -980.00 on 611100 (5 entries), Journal entries by hand $ -320.00 on 601100, Linked costs not capitalised $ 240.00 on 609100, Bill lines that are not goods $ -150.00 and Count results $ 144.00 on 601100; total $ -1,066.00.](images/en/09_residue_breakdown.png)

The verdict is **Fix the operation**: each cause has its own fix, and a single entry against the residue would hide them. The residue moves by itself as each one is fixed.

### ST-10 Stock circuit documents

The same residue, document by document, in up to four findings per circuit. Its findings do not move the open difference of the run: they explain the one of ST-01.

![The four ST-10 findings of Summit Outdoor Stores LLC: billed and not received $ 1,500.00 (Open), stock entries in the purchases $ 144.00 (Corrected), an entry by hand $ -320.00 (Open) and received and not billed $ -2,480.00 (Under review); total $ -1,156.00.](images/en/10_documents.png)

| Finding | What it lists | Verdict | What the audit prepares |
|---|---|---|---|
| Received and not billed | Order lines with more received than billed at the closing date: order, vendor, product, ordered date, quantities received and billed, value. | Closing adjustment | Debit purchases / credit **Bills to be received** (by vendor): the receipt already posted the stock against the change in stock. Reversed on the 1st. |
| Billed and not received | Order lines with more billed than received. | Closing adjustment | Debit **Stock to be received** / credit change in stock: the bill already posted the purchase. Reversed on the 1st. |
| Stock entries in the purchases | Valuation entries of receipts, deliveries, returns, counts or value adjustments that went to a purchase account, grouped by product category and by which account of the category sent them there. | Entry required | Reclassification: credit the purchase accounts, debit the change in stock. No reversal. |
| Entries by hand | Miscellaneous entries on the purchases or the change in stock without a bill or stock move. | Accounting decides | Nothing: reclassify each one or keep its support. |

Only order lines whose products post their receipts (stock input account) to an account of the circuit are read. A dropshipped line is read like a receipt: it waits for its bill like one.

#### Present the order lines at the close

<ol class="steps">
<li>Open the finding <em>received and not billed</em>. <strong>What do I do?</strong> says to register the bill of each order line and, at the close, to present it with the closing adjustment.</li>
<li>Click <strong>Present the purchases received and not billed (reversed on the first day of the next month)</strong> in the finding, or <strong>Closing adjustment</strong> in its header (for goods billed and not received the button reads <em>Present the goods billed and not received as stock to be received</em>). The wizard of the engine opens: check the closing date, the reversal date (first day of the next month), the journal and the preview of the lines, and confirm.</li>
<li>Two draft entries are created: the adjustment on the closing date and its reversal. The finding goes <em>Under review</em> and shows a <strong>Closing adjustment</strong> smart button that opens the entry. Accounting posts both; the next runs do not measure them.</li>
</ol>

![The ST-10 finding of the jackets received and not billed, after its closing adjustment: Under review, verdict Closing adjustment, the Closing adjustment smart button at the top and the questions What happened?, Why does it matter?, Who? (Purchasing) and What do I do?](images/en/11_unbilled.png)

![Its breakdown: P00010, Trailgear Wholesale LLC, Rain Shell Jacket, ordered on 12/13/2026: received 40, billed 0, $ -2,480.00 on 120100 Merchandise in Stock.](images/en/12_unbilled_lines.png)

![The closing adjustment in draft, Closing adjustment ST-10 2026-12 dated Dec 13: 601100 Purchases of Merchandise debit $ 2,480.00 against 211100 Bills to receive credit $ 2,480.00 for Trailgear Wholesale LLC; the chatter names its reversal.](images/en/13_closing_entry.png)

#### Reclassify the stock entries posted to the purchases

<ol class="steps">
<li>Open the finding <em>stock entries put … in the purchases</em>. Each line says the category and why its entries ended there, for example <em>601100 is the expense account of the category</em> (or its stock input, stock output or price difference account), or that the account is not one of the category (it comes from the product or the location).</li>
<li>First correct the account named in the line, so it does not happen again.</li>
<li>Click <strong>Prepare the reclassification in draft</strong> in the finding (or <strong>Generate by process</strong> in its header). It credits the purchase accounts and debits the change in stock (the preferred account of the role, or its only account), in the audit journal or the first general journal, with the reference <em>Reclassification ST-10 &lt;circuit&gt;</em>. A dialog says what was created; the finding is marked <em>Corrected</em> and shows an <strong>Entry</strong> smart button.</li>
</ol>

![The ST-10 finding of the stock entries in the purchases: amount $ 144.00 on 601100 Purchases of Merchandise, resolution Draft entry for review; its breakdown line Merchandise, stock moves: 601100 is the expense account of the category, $ 144.00.](images/en/14_stock_purchase.png)

![The reclassification in draft, Reclassification ST-10 Merchandise: 601100 Purchases of Merchandise credit $ 144.00, 611100 Change in Merchandise debit $ 144.00.](images/en/15_reclassification.png)

Reclassifying does not change the residue: it puts each amount in its account. Once posted, ST-01 shows it as the cause *Reclassifications prepared by the audit*.

#### Entries by hand

![The ST-10 finding of the entries by hand: MISC/2026/12/0001 (Shopping bags and labels taken from the purchases) of 12/12/2026, $ -320.00 on 601100.](images/en/16_manual.png)

The audit prepares nothing for them: Accounting decides entry by entry, and either reclassifies it or keeps its support and dismisses the finding with the reason.

### When they do not apply

| Situation | ST-01 / ST-10 |
|---|---|
| The company never valued nor moved any stock | *Does not apply* (every check of the Inventory branch) |
| Periodic inventory | *Does not apply* |
| No circuit declared and the chart does not need one | *Does not apply*, with the reason |
| Inventory method not declared | *Could not be evaluated* |
| Perpetual inventory, circuits expected but none declared | *Could not be evaluated* |
| A circuit whose purchases or change in stock role has no account mapped | The coverage says *The circuit … has no account mapped for …*; *Could not be evaluated* when no other circuit raises a finding |

![The coverage of Summit Outdoor Co., which keeps Odoo's standard valuation: ST-01 and ST-10 Does not apply (no purchase circuit declared and its chart does not need one), while ST-02 and ST-03 raise their findings.](images/en/05_coverage_standard.png)

## Worked examples

The demo has two companies. **Summit Outdoor Co.** keeps Odoo's standard valuation and declares no circuit. **Summit Outdoor Stores LLC** sells merchandise and keeps purchases (601100), change in merchandise (611100), freight on purchases (609100) and merchandise in stock (120100) apart, with the circuit *Merchandise*. The run covers 2026-12-01 to 2026-12-13 and is made by the auditor Hannah Lowe.

**1. A company that needs no circuit.** Summit Outdoor Co. posts its receipts and bills through the stock interim accounts. ST-01 and ST-10 report *Does not apply*: *Summit Outdoor Co. has declared no purchase circuit and its chart does not need one: Odoo's standard valuation posts purchases straight to the stock or expense accounts, with no purchases / change in stock pair to reconcile.* The reason goes on to name the checks that read the pending receipts and bills (PU-01 and PU-02).

**2. The residue of the merchandise circuit.** In December, Summit Outdoor Stores LLC:

| Document | Amount | Account | Cause in ST-01 |
|---|---|---|---|
| Receipts SJS/IN/00001 and SJS/IN/00002 (STJ/2026/12/0001 to 0003) and bills BILL/2026/12/0001 and 0002 of the orders P00009, P00010 and P00011 | 980.00 | 611100 | Receipts with a purchase order against their bills: $ -980.00, 5 entries |
| MISC/2026/12/0001, shopping bags and labels taken from the purchases | 320.00 | 639100 / 601100 | Journal entries by hand: $ -320.00 |
| Ridgeline Freight LLC, bill RF-10611 | 240.00 | 609100 | Linked costs not capitalised: $ 240.00 |
| Trailgear Wholesale LLC, refund TW-NC-0912 (rebate) | 150.00 | 601100 | Bill lines that are not goods: $ -150.00 |
| Count STJ/2026/12/0004: 3 Trail Running Shoes short at $ 48.00 | 144.00 | 120100 / 601100 | Count results: $ 144.00 |

Receipts and bills of storable goods both post to 611100 (the stock input account of the category). The $ -980.00 is the jackets received and not billed ($ -2,480.00) plus the socks billed and not received ($ 1,500.00); P00009 (60 shoes and 300 socks) was received and billed at the same value and cancels out. Purchases $ -326.00 (144.00 − 150.00 − 320.00) plus change in stock $ -980.00 plus linked costs $ 240.00 leave **$ -1,066.00**. The reconciliation by document gives the same figure: $ 144.00 of stock entries in the purchases − $ 2,480.00 received and not billed + $ 1,500.00 billed and not received − $ 320.00 of entries by hand + $ 240.00 of linked costs − $ 150.00 of bill lines that are not goods; not explained: $ 0.00.

**3. Goods received and not billed.** Order P00010: 40 Rain Shell Jackets at $ 62.00 received, no bill at the close. ST-10 lists $ -2,480.00. The receipt already posted the stock against the change in stock, so the closing adjustment presents the purchase: debit 601100 $ 2,480.00, credit 211100 Bills to receive $ 2,480.00 for Trailgear Wholesale LLC, dated Dec 13, reversed in draft on Jan 1, 2027. PU-01 raises the same order for $ 2,480.00.

**4. Goods billed and not received.** Order P00011: 200 Merino Hiking Socks at $ 7.50 billed (TW-55377) and not received. ST-10 lists $ 1,500.00, with the verdict *Closing adjustment*: debit 121100 Products to receive (Stock to be received), credit 611100 Change in Merchandise. PU-02 raises the same order.

**5. A count posted to the purchases.** The inventory adjustment location of the company posts to 601100, so the 3 shoes missing in the count ($ 144.00) went to the purchases. ST-03 raises the shortfall; ST-10 raises the stock entry in the purchases, and its reclassification (credit 601100, debit 611100, $ 144.00) is prepared in draft.

**6. An entry by hand.** The $ 320.00 of shopping bags and labels moved from purchases to store supplies is listed by ST-10 for Accounting to decide; nothing is prepared.

The open difference of the run, $ -1,210.00, is the residue of ST-01 ($ -1,066.00) plus the shortfall of ST-03 ($ -144.00): ST-10, PU-01 and PU-02 do not add to it.

## Frequently asked errors

| What you see | Why | How to fix it |
|---|---|---|
| ST-01 and ST-10 *Could not be evaluated*, *inventory method* | The company has not answered the inventory method. | Set it in the settings. |
| ST-01 *Could not be evaluated*, perpetual but no circuit | The company keeps a perpetual inventory, its chart needs circuits and none is declared. | Declare the circuits. |
| *The circuit … has no account mapped for …* | A role of the circuit has no account for that company. | Map the role in Account roles by company. |
| The residue is the whole of the purchases | The change in stock is not being posted: the circuit is not kept, or the company is really periodic. | Check the inventory method and the accounts of the categories. |
| ST-10 explains the order lines but proposes no closing adjustment | **Stock to be received** or **Bills to be received** has no account; the verdict note names the missing role. | Map the role. |
| A residue that keeps coming back after the reclassification | The account of the category or location still sends stock entries to the purchases. | Correct the account named in the breakdown line. |

## Frequently asked questions

**I keep Odoo's standard valuation: do I need circuits?**
No. ST-01 and ST-10 then say they do not apply, and why. PU-01 and PU-02 read your pending receipts and bills, and ST-02 and ST-03 your count.

**Does it post anything?**
No. The closing adjustments and the reclassification are written in draft only when you ask for them; Accounting posts them.

**Why does ST-10 not move the open difference?**
Because it explains the same amount as ST-01 piece by piece: adding both would count the residue twice.

**A branch of a company: does it declare its own circuits?**
No. It uses the circuits of its parent and is measured on its own entries.

**Can a company have several circuits?**
Yes, one per kind of goods. Each one raises its own finding.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
