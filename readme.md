
# Mortgage Application Tracker

## Website Goal

The Mortgage Application Tracker is a full-stack web application designed to help manage mortgage customers, applications and supporting documentation. It provides a centralised system for recording customer details, tracking application progress and managing the documents associated with each application.

## Project Background and Development

This project was developed as a follow-up to my previous **Mortgage Application Calculator**, created as part of the JavaScript module.

The original project focused on mortgage affordability, repayment calculations, comparing mortgage providers and a document checklist.

Building on that idea, this project introduces Python, Flask and PostgreSQL to create a database-driven Mortgage Application Tracker. It moves beyond mortgage calculations to managing customer records, mortgage applications and supporting documents.

Together, the two projects demonstrate progression from a front-end JavaScript application to a full-stack web application incorporating server-side processing and relational database management.

## Design

The application uses a clean and consistent layout, with navigation providing access to the main sections. Bootstrap and custom CSS are used to create a responsive interface that is easy to navigate.

## Database Design

The application uses a relational database consisting of four main tables:

- **Customer** – Stores customer information.
- **Application** – Stores mortgage application details.
- **ApplicationCustomer** – Links customers to applications, allowing multiple customers to be associated with an application.
- **Document** – Stores supporting document information linked to mortgage applications.

SQLAlchemy relationships and cascading deletes maintain the relationships between records and help preserve database integrity.

## Entity Relationship Diagram

The following diagram illustrates the database structure and relationships.

![Mortgage Application Tracker database schema](docs/database_schema.webp)

## Website Pages

The application includes the following pages:

- **Dashboard** – Provides an overview and navigation to the main sections.
- **Customers** – View, add, edit and delete customer records.
- **Applications** – View, create, edit and delete mortgage applications.
- **Application Details** – View individual application information and associated customers and documents.
- **Documents** – Manage supporting documents linked to mortgage applications.

## Main Features

- Full CRUD functionality for customers, applications and documents.
- Multiple customers can be linked to a single mortgage application.
- Mortgage applications can contain multiple supporting documents.
- Application and document information is displayed dynamically.
- SQLAlchemy relationships manage linked records.
- Cascading deletes remove associated records when their parent records are deleted.
- Responsive layout using Bootstrap and custom CSS.

## Site Structure

```text
mortgage_application_tracker/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── customers.html
│   ├── customer_edit.html
│   ├── applications.html
│   ├── application_detail.html
│   ├── edit_application.html
│   ├── documents.html
│   └── edit_document.html
│
├── static/
│   └── css/
│       └── style.css
│
└── docs/
    └── database_schema.webp
```

## Technologies Used

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- PostgreSQL
- SQLite (local development)
- Jinja2
- HTML5
- CSS3
- Bootstrap 5
- Google Fonts – Poppins
- Visual Studio Code
- Git and GitHub

## Running the Project Locally

1. Clone the repository:

   ```bash
   git clone <your-github-repository-url>
   ```

2. Navigate into the project directory:

   ```bash
   cd mortgage_application_tracker
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

4. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Configure the database.

   For local development using SQLite:

   Windows PowerShell:

   ```powershell
   $env:DATABASE_URL = "sqlite:///mortgages.db"
   ```

   macOS/Linux:

   ```bash
   export DATABASE_URL="sqlite:///mortgages.db"
   ```

6. Start the Flask application:

   ```bash
   flask --app app run --debug
   ```

7. Open the application in your browser:

   ```text
   http://127.0.0.1:5000
   ```

## Deployment

The application is configured for deployment using PostgreSQL as the production database.

Add the PostgreSQL database connection string as an environment variable named `DATABASE_URL` in the hosting platform.

**Live Website:** Add deployed URL here.

**GitHub Repository:** Add repository URL here.

## Use of AI

AI tools, including ChatGPT, Microsoft Copilot and Gemini, were used throughout development as learning and support tools.

They assisted with understanding Python and Flask concepts, debugging errors, reviewing code and improving documentation. The application was developed and implemented as part of the coursework, with AI used to support the learning process rather than generate the entire project.

## Learning Outcome

This project provided practical experience in developing a full-stack web application using Python, Flask and SQLAlchemy.

It improved my understanding of relational database design, table relationships, CRUD operations, server-side processing, Jinja templates and application deployment.

It also provided an opportunity to build on my previous JavaScript mortgage calculator and develop a more comprehensive database-driven application.

## Credits

### Bootstrap

The Bootstrap framework and stylesheet were sourced from the [Bootstrap
CDN](https://getbootstrap.com/).

### Custom Font

Poppins was sourced from [Google Fonts](https://fonts.google.com/).

### Artificial Intelligence

#### ChatGPT/CoPilot/Gemini

-   Used to review code and identify potential corrections.
-   Used to explain Python, Flask and SQLAlchemy concepts.
-   Used to assist with understanding database relationships and CRUD
    functionality.
-   Used to assist with rewording and improving project documentation.
-   Used to develope a base css styling while developing, testing and debugging.

### Ferdia O'Brien - Director of Engineering - Scorebuddy

- Reviewed and critiqued the code where needed

All AI suggestions were reviewed and considered in the context of the
assignment requirements.
