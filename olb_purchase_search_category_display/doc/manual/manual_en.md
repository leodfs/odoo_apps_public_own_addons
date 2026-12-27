---
title: Purchase Search Category Display
subtitle: The category (or brand) of each product in the product search of requests for quotation and purchase orders, and the search by it.
edition: Community and Enterprise
---

## Overview

*Product Search Category Display* shows the category of each product (usually its brand) as a tag in the product search, and finds the products by it, with several words in any order. This free link turns it on in the lines of requests for quotation and purchase orders.

### What you get

| Feature | What it does |
|---|---|
| Brand in the dropdown | The **Product** column of the purchase lines (and the line form) shows the name, the internal reference and the category tag of each product. |
| Search by brand | Typing the brand lists its products; brand and name can be typed in any order (*mann filter*, *filter mann*). |
| Vendor codes kept | When the vendor has its own product name or code, the dropdown still shows them, with the brand tag, and still finds the product by them. |
| Documents unchanged | The description of the line, the vendor bill and the documents keep Odoo's product name, without the brand. |
| Options of the company of the order | In a multi-company database, the settings of the company of the purchase order apply. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Purchase |
| Own modules it needs | Product Search Category Display |
| Installed by itself with | Purchase and Product Search Category Display |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

This is a link module. Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself the moment the last of Purchase and Product Search Category Display is installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to Product Search Category Display, and restart the Odoo server.</li>
<li>If Purchase and Product Search Category Display were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Purchase Search Category Display</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

The options (show the category, search by it, which part of the category) are in <span class="menu">Settings › General Settings › Product Search</span>, and are explained in the manual of *Product Search Category Display*.

## In the request for quotation

In a line of a request for quotation, type in the **Product** column. *filter mann* lists the MANN FILTER filters, each with its internal reference and its brand as a tag:

![filter mann lists the MANN FILTER filters](images/en/01_brand.png)

Once chosen, the line takes Odoo's description (or the vendor's name and code, as Odoo does), without the brand; so does the vendor bill:

![The purchase line keeps Odoo's description](images/en/02_line.png)

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when Purchase and Product Search Category Display are both installed.

**Can I still search by the vendor's product code?**
Yes. The product codes and names of the vendor (on the *Purchase* tab of the product) are found and shown as in Odoo.

**Where else does the brand appear?**
In quotations and sales orders with *Sale Search Category Display*, and in the Point of Sale with *POS Product Category Display*.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
