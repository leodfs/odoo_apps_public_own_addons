---
title: MRP Stock Guide Format
subtitle: The components of each kit grouped under the kit on the printed remission guide, as on Odoo's delivery slip. Free: download it with Stock Guide Format and it installs by itself when Manufacturing is there.
edition: Community and Enterprise · Free
---

## Overview

A kit (a bill of materials of type *Kit* in **Manufacturing**) is delivered as its components: a sale of 12 gift boxes moves 12 bags of coffee beans and 24 bags of ground coffee. Odoo's delivery slip groups those components under the name of the kit; the remission guide of **Stock Guide Format** listed them one by one, mixed with the other products. This small free module brings the kit sections to the guide.

!!! note "Sample data"
    Every piece of data in this manual is fictitious: the company (Empresa Demo S.A.C.), its customers, suppliers, people, plates and document numbers.

### What you get

| Feature | What it does |
|---|---|
| Kit sections | On the printed guide, the components of each kit follow a line with the name of the kit, with their quantities (and their lot or serial number when the guide prints them). |
| Other products | The products that are not part of a kit follow under *Products not associated with a kit*. |
| Packages | When the transfer uses packages, the components packed in a box stay in the section of their box; only the kits left out of the boxes get a kit section. Each component is printed once. |
| Installed by itself | Download it with Stock Guide Format (Odoo Apps does not add it): Odoo installs it when Manufacturing and Stock Guide Format are both installed; nothing to configure. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo applications | Inventory and Manufacturing |
| Own modules it needs | Stock Guide Format |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

<ol class="steps">
<li>Download it together with the modules it links: Odoo Apps does not include it with them. Copy its folder into your custom addons path (or add it to your Odoo.sh repository), next to the modules it links, and restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span> and click <span class="menu">Update Apps List</span>. There is nothing to activate: Odoo installs it by itself as soon as the modules it links are installed. If they were already installed, search for <strong>MRP Stock Guide Format</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Use

There is nothing to set up in this module. The kit comes from Manufacturing: a bill of materials with **BoM Type** *Kit*.

![The bill of materials of the Coffee gift box, of type Kit, with its two components](images/en/01_kit_bom.png)

Sell or deliver the kit as usual and print the guide of the transfer (**Print › Remission Guide**). The components are grouped under the kit:

![The products of the guide: the Coffee gift box section with its components, then the products not associated with a kit](images/en/02_guide_kits.png)

**Example.** COMERCIAL LAGO AZUL S.A.C. buys 12 *Coffee gift boxes* (each one bag of roasted coffee beans and two bags of ground coffee) and 20 bags of cocoa powder. Guide T001-00000052 prints a *Coffee gift box* line with 12 bags of beans and 24 of ground coffee under it, then *Products not associated with a kit* with the 20 bags of cocoa powder.

### With packages

When the delivery puts products in packages, the guide prints one section per package, as Stock Guide Format always does. The components of a kit that went into a box are printed in that box, with the name of the kit next to each one; the loose products follow under *Products with no package assigned*.

![A delivery with the gift boxes packed in a carton: the carton section with the components, then the ground coffee outside the carton](images/en/03_guide_box.png)

**Example.** TEXTILES ANDINOS S.A.C. receives 8 gift boxes packed in carton CARTON-001 and 10 loose bags of ground coffee. Guide T001-00000053 prints the 8 bags of beans and 16 of ground coffee in the carton, and the 10 loose bags under *Products with no package assigned*: 26 bags of ground coffee in total, each one printed once.

## Good to know

- Only bills of materials of type *Kit* make a section. Products made with a manufacturing order are ordinary products on the guide.
- The quantities are the ones really moved by the transfer, like the rest of the guide.
- Without kits in the transfer, the guide is exactly the one of Stock Guide Format.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot with the whole message.
