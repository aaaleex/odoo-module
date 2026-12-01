# Odoo Library Module

An Odoo 18 module to manage a library: books, members and loans. Built as a coursework project.

## Features

- **Books:** ISBN, title, author, publisher, year, genre and availability
- **Members:** DNI, name, surname, phone, email and active status
- **Loans:** ID, member, book, loan date, due date, returned flag and notes
- Loan history inside each book and member form
- Format checks for DNI and phone number
- The due date cannot be earlier than the loan date
- Identifiers and names are converted to uppercase in the forms
- Demo data: 10 books, 10 members and 6 loans

## Access groups

| Group | Read | Edit | Create | Delete |
|---|:---:|:---:|:---:|:---:|
| Administrador biblioteca | Yes | Yes | Yes | Yes |
| Gestor biblioteca | Yes | Yes | Yes | No |
| Empleado biblioteca | Yes | No | No | No |

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/aaaleex/odoo-module.git
   ```

2. Copy the `biblioteca3` folder into your Odoo addons path. Keep the folder name, because the code references it.
3. Restart Odoo.
4. Enable developer mode and click **Update Apps List**.
5. Search for **biblioteca** and install it.
6. Assign your user to one of the library groups.

The demo data is declared in the `data` section of the manifest, so it is loaded when the module is installed.

## Project structure

```text
biblioteca3/
├── __manifest__.py
├── demo/                 # Demo records
├── models/               # Book, member and loan models
├── security/             # Groups and access rights
├── static/description/   # Module icon
└── views/                # List views, forms and menus
```

## Author

The module manifest lists **Enrique Triguero Serrano** as its author.
