---
title: Sale Search Category Display
subtitle: The category (or brand) of each product in the product search of quotations and sales orders, and the search by it.
edition: Community and Enterprise
---

## Overview

*Product Search Category Display* shows the category of each product (usually its brand) as a tag in the product search, and finds the products by it, with several words in any order. This free link turns it on in the lines of quotations and sales orders.

### What you get

| Feature | What it does |
|---|---|
| Brand in the dropdown | The **Product** column of the order lines (and the line form) shows the name, the internal reference and the category tag of each product. |
| Search by brand | Typing the brand lists its products; brand and name can be typed in any order (*mobil oil*, *oil mobil*). |
| Documents unchanged | The description of the line, the invoice and the electronic documents keep Odoo's product name, without the brand. |
| Options of the company of the order | In a multi-company database, the settings of the company of the quotation apply. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Sales |
| Own modules it needs | Product Search Category Display |
| Installed by itself with | Sales and Product Search Category Display |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

This is a link module. Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself the moment the last of Sales and Product Search Category Display is installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to Product Search Category Display, and restart the Odoo server.</li>
<li>If Sales and Product Search Category Display were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Sale Search Category Display</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

The options (show the category, search by it, which part of the category) are in <span class="menu">Settings › General Settings › Product Search</span>, and are explained in the manual of *Product Search Category Display*.

## In the quotation

In a line of a quotation, type in the **Product** column. Typing a brand, *castrol*, lists its products, each with its internal reference in grey and its brand as a tag:

![castrol lists the CASTROL products](images/en/01_brand.png)

Type the brand and a word of the name, in any order: *oil mobil* keeps only the MOBIL oil, although the CASTROL one has the same name.

![oil mobil finds only the MOBIL oil](images/en/02_words.png)

Once chosen, the line takes Odoo's description, without the brand; so do the invoice and its documents:

![The line keeps Odoo's description](images/en/03_line.png)

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when Sales and Product Search Category Display are both installed.

**Where else does the brand appear?**
In the lines of purchase orders with *Purchase Search Category Display*, and in the Point of Sale with *POS Product Category Display*. Quotation templates, the separate lists of sales order lines and invoices keep Odoo's product search.

**Can I search by a whole internal reference or barcode?**
Yes: it gives only that product, as in Odoo.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
