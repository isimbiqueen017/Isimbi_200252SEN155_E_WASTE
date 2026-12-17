# ♻️ E-WasteTrace Rwanda
## Oracle-Based Electronic Waste Management and Tracking System

**Promoting Responsible E-Waste Management for a Cleaner and Safer Rwanda**

---

## 1. Project Identity

| Item | Description |
|---|---|
| Project Name | E-WasteTrace Rwanda |
| Student Name | Isimbi Queen |
| Student ID | 202552SEN155 |
| Group | I |
| Course | Database Development with PL/SQL |
| Database | Oracle Database |
| PDB Name | E WASTE TRACE ADMIN |
| Repository | E-WasteTrace Rwanda |
| Domain | Environment and Climate |

## 2. Project Overview

E-WasteTrace Rwanda is an Oracle-based electronic waste management system designed to improve how electronic waste is reported, collected, monitored, tracked, repaired, refurbished, and recycled in Rwanda.

The project addresses the growing challenge of electronic waste management by providing a digital approach to registering discarded electronic devices and monitoring their movement throughout the recovery process.

The system uses unique QR-based device records to identify and track electronic devices. It also incorporates a recovery recommendation mechanism to help identify suitable recovery options depending on the condition of each device.

The project aims to support responsible electronic waste management, improve information management, encourage recycling practices, and contribute to environmental protection in Rwanda.

## 3. Problem Statement

Electronic waste, commonly known as e-waste, includes discarded computers, mobile phones, televisions, batteries, and other electronic equipment.

Improper management of electronic waste can contribute to environmental pollution and create challenges for people responsible for collecting, handling, and recycling discarded electronic devices.

In Rwanda, effective electronic waste management requires better ways to register discarded devices, coordinate collection activities, monitor device conditions, and track their final recovery destinations.

Without an organized information management system, monitoring the movement and recovery status of electronic devices can become difficult.

E-WasteTrace Rwanda aims to address these challenges through an Oracle-based digital system that supports electronic waste registration, tracking, collection management, and recovery recommendations.

## 4. Project Objectives

### 4.1 Main Objective

To develop an Oracle-based electronic waste management system that improves the registration, collection, tracking, and recovery of electronic waste in Rwanda.

### 4.2 Specific Objectives

1. To provide a system for registering discarded electronic devices.
2. To facilitate electronic waste reporting and collection management.
3. To use unique QR-based records to identify and track electronic devices.
4. To monitor the movement and recovery status of electronic waste.
5. To recommend suitable recovery options, including repair, refurbishment, and recycling.
6. To maintain organized electronic waste information in an Oracle database.
7. To generate reports that support electronic waste management and decision-making.
8. To promote responsible electronic waste management and environmental protection.

## 5. Main System Features

- **Device Registration:** Register discarded electronic devices and store their information.
- **QR-Based Digital Device Passport:** Assign a unique QR-based identity to each registered device.
- **E-Waste Reporting:** Allow users to report electronic devices that need proper management.
- **Collection Management:** Support the organization and monitoring of electronic waste collection activities.
- **Device Tracking:** Monitor device movement and status throughout the management process.
- **Recovery Recommendations:** Identify suitable recovery options such as repair, refurbishment, or recycling.
- **Administrator Management:** Support the administration and monitoring of electronic waste records.
- **Database Management:** Store and manage electronic waste information using Oracle Database.
- **Reporting and Analytics:** Generate useful information about registered devices, collection activities, and recovery outcomes.

## 6. Data Sources

The project uses research information about electronic waste management in Rwanda to support its data collection and analysis activities.

### Main Data Sources

1. **Rwanda Environment Management Authority (REMA)** — *Study on E-waste Status in Rwanda.*  
   [Access the REMA E-Waste Study](https://www.rema.gov.rw/uploads/media/Study_on_E-wastes_status_in_Rwanda.pdf)

2. **International Telecommunication Union (ITU)** — *Rwanda E-Waste Country Information.*  
   [Access the ITU Rwanda E-Waste Page](https://www.itu.int/en/ITU-D/Environment/Pages/Priority-Areas/E-waste/Country%20Pages/Rwanda.aspx)

### Dataset Information

| Item | Details |
|---|---|
| Main source | REMA E-Waste Study |
| Additional source | ITU Rwanda E-Waste Country Information |
| Data format | Insert the actual collected data format |
| Dataset size | Insert the actual dataset size |
| Licence | Verify and insert the applicable licence |
| Dataset documentation | `data/dataset_card.md` |

The original research sources and the project's collected or prepared dataset should be documented separately. The dataset card should explain the data origin, format, size, licence, quality issues, and preparation process.

## 7. Business Process

The business process describes how electronic waste moves through the system, from initial reporting to its final recovery destination.

### Main Actors

- **Users:** Report unwanted electronic devices that require proper management.
- **Administrator:** Reviews reports, manages records, and monitors collection activities.
- **Collection Team:** Collects electronic waste from reported locations.
- **Recycling Centers:** Receive collected electronic waste and handle appropriate recovery activities.

### Business Process Steps

1. A user registers or reports an unwanted electronic device.
2. The system records the electronic waste information.
3. The administrator reviews the submitted report.
4. The administrator assigns a collection task.
5. The collection team collects the reported device.
6. The device is transported to an appropriate recovery center.
7. The device is assessed for a suitable recovery option.
8. The device is repaired, refurbished, or recycled as appropriate.
9. The device status is updated in the system.

**Business Process Diagram:** See `04_Business_Process/`.

**Modeling Tool:** Insert the actual tool used, such as draw.io.

## 8. Repository Structure

The repository is organized into folders representing the different phases of the project.

### Existing Project Phase Folders

```text
E-WasteTrace-Rwanda-/
│
├── README.md
├── 02_Research_and_Analysis/
├── 03_Data_Collection/
├── 04_Business_Process/
├── 05_Database_Design/
├── 06_System_Design/
├── 07_System_Development/
├── 08_Testing_and_Results/
├── 09_Presentation/
└── E-WasteTrace Rwanda project/
```

### Additional Phase VII Documentation Structure

The following folders should be added or integrated into the existing repository as the final documentation is completed.

```text
E-WasteTrace-Rwanda-/
│
├── README.md
│
├── data/
│   ├── raw/
│   └── dataset_card.md
│
├── docs/
│   ├── research/
│   │   └── research_log.md
│   ├── proposal/
│   ├── business_process/
│   ├── design/
│   │   ├── normalization.md
│   │   ├── erd.png
│   │   └── data_dictionary.md
│   ├── pipeline/
│   │   └── data_pipeline.png
│   ├── presentation/
│   │   └── final_presentation.pptx
│   └── phase6_report.pdf
│
├── database/
│   └── setup/
│
├── plsql/
│   ├── procedures/
│   ├── functions/
│   ├── packages/
│   ├── analytics/
│   └── triggers/
│
├── queries/
│   └── audit_log_queries.sql
│
├── tests/
├── trace/
│
├── innovation/
│   ├── README.md
│   ├── source_files/
│   └── screenshots/
│
└── screenshots/
```

**Note:** This is the target documentation structure from the Phase VII assignment. Add the folders and files as you complete them, while preserving your existing phase work.

## 9. Database Design

The project uses Oracle Database to store, organize, and manage electronic waste information.

Database design focuses on organizing data into related tables, maintaining data integrity, reducing unnecessary duplication, and supporting efficient information retrieval.

The database design documentation includes:

- Entity Relationship Diagram (ERD).
- Database normalization.
- Data dictionary.
- Primary keys and foreign keys.
- Relationships between database entities.
- Table structures and constraints.

**Database Design Documentation:** `05_Database_Design/`

**ERD:** Insert a link to your ERD image.

**Data Dictionary:** Insert a link to your data dictionary.

## 10. System Design and Development

System design describes the architecture, components, and interaction of the E-WasteTrace Rwanda system.

System development focuses on implementing the database and its required operations using Oracle technologies.

The development phase includes database creation, table creation, SQL queries, PL/SQL programming, and integration of the system components.

- **System Design:** `06_System_Design/`
- **System Development:** `07_System_Development/`

### Technologies Used

| Technology | Purpose |
|---|---|
| Oracle Database | Database management and storage |
| SQL | Data definition and manipulation |
| PL/SQL | Database programming and business logic |
| SQL Developer / SQL*Plus | Database development and execution |
| GitHub | Project version control and documentation |
| QR Technology | Device identification and tracking |
| draw.io | Business process and system diagrams, if used |

## 11. PL/SQL Implementation

PL/SQL is used to implement database operations and business rules within the Oracle database.

The implementation documentation covers:

- **Procedures:** Perform specific database operations.
- **Functions:** Return calculated or requested information.
- **Packages:** Organize related PL/SQL procedures and functions.
- **Triggers:** Enforce database rules when specified database operations occur.
- **Cursors:** Support processing of query results.
- **Analytical Queries:** Generate useful information from stored electronic waste records.

The actual procedures, functions, packages, and triggers implemented in the project are documented in their respective folders.

## 12. Security and Auditing

Security is important for protecting electronic waste information and ensuring that database operations follow the defined business rules.

The project documents the following security measures:

1. **Access Control:** Restrict database operations according to user privileges.
2. **Rule Enforcement:** Use triggers to control permitted and denied database operations.
3. **Auditing:** Record relevant database activities and denied operations.
4. **SQL Injection Protection:** Use safe query practices, including bind variables where applicable.
5. **Database Protection:** Protect database credentials and connection information.

The audit log supports monitoring by recording relevant information about database operations, including the user, date, table, operation, and result.

**Security and Testing Documentation:** `08_Testing_and_Results/`

## 13. System Innovation

The main innovation of E-WasteTrace Rwanda is the **QR-Based Digital Device Passport**.

This innovation provides each registered electronic device with a unique digital identity that supports its identification and tracking throughout the electronic waste management process.

### Main Innovation Components

- Unique QR-based device identification.
- Digital device information records.
- Monitoring of device status and movement.
- Recovery recommendation mechanism.
- Improved traceability of electronic waste.

### Expected Benefits

- Easier identification of electronic devices.
- Improved tracking of device movement.
- Better monitoring of recovery activities.
- Support for responsible electronic waste management.
- Improved access to device information.

**Innovation Documentation:** `innovation/README.md`

**Implementation Tool:** Insert the actual tool and version used.

**Database Connection:** Explain how the innovation connects to your Oracle PDB.

The innovation must be connected to the actual Oracle database and demonstrated live. Document only the features that have been implemented and tested.

## 14. Data Pipeline

The data pipeline explains how information moves from its original source through the different project phases until it produces useful results.

The E-WasteTrace Rwanda data pipeline follows these stages:

1. **Data Source:** Collect electronic waste information from the identified research sources.
2. **Data Quality and Design:** Examine the collected data, identify quality issues, normalize the data, and prepare the database design.
3. **Database Creation:** Create the Oracle database environment, users, tablespaces, and required tables.
4. **Data Cleaning and Loading:** Prepare, clean, and load the collected data into the database.
5. **Business Logic:** Implement procedures, functions, packages, and analytical queries using PL/SQL.
6. **Rules, Security and Auditing:** Apply database triggers, access control, and audit logging.
7. **Innovation:** Connect the selected interactive tool to the Oracle database.
8. **Final Results:** Produce useful reports, tracking information, recovery recommendations, and other system outputs.

**Data Pipeline Diagram:** `docs/pipeline/data_pipeline.png`

## 15. Testing and Results

Testing is performed to verify that the system works according to its requirements.

The testing phase focuses on:

- Database creation and connection.
- Table creation and relationships.
- Data insertion, updating, and retrieval.
- PL/SQL procedure execution.
- Function execution.
- Trigger execution.
- Security and access control.
- Audit log verification.
- Innovation integration.

Testing results and supporting screenshots are stored in:

`08_Testing_and_Results/`

## 16. Challenges and Solutions

During the development of the project, several challenges may arise.

The final documentation should describe the actual challenges experienced and how they were resolved.

Examples of areas to document include:

| Challenge Area | Solution to Document |
|---|---|
| Data collection | How reliable electronic waste information was identified and organized. |
| Data quality | How missing, duplicated, or inconsistent records were handled. |
| Database design | How tables and relationships were organized and normalized. |
| Oracle configuration | How database connection and configuration problems were resolved. |
| PL/SQL development | How programming errors and database rule problems were corrected. |
| System integration | How the innovation was connected to the Oracle database. |

Replace these examples with the real challenges and solutions encountered during development.

## 17. Future Improvements

Future improvements may include:

1. Developing a more advanced QR scanning interface.
2. Improving device tracking and status notifications.
3. Expanding the recovery recommendation mechanism.
4. Integrating more recycling and refurbishment centers.
5. Improving system reports and analytical dashboards.
6. Introducing additional security and access management features.
7. Supporting wider electronic waste management activities across Rwanda.

These improvements would help increase the usefulness, efficiency, and scalability of the system.

## 18. How to Run the Project

The project uses Oracle Database and PL/SQL.

### Requirements

- Oracle Database.
- Oracle SQL Developer or SQL*Plus.
- Access to your project Oracle PDB.
- Git (for downloading the repository).

### Step 1: Clone the Repository

```bash
git clone https://github.com/isimbiqueen017/E-WasteTrace-Rwanda-.git
```

### Step 2: Open the Project

```bash
cd E-WasteTrace-Rwanda-
```

### Step 3: Connect to Oracle

Open SQL Developer or SQL*Plus and connect using your Oracle database credentials and your project PDB.

### Step 4: Execute Database Scripts

Execute the SQL scripts in the order documented in your database setup folder.

The execution sequence should cover:

1. PDB creation and configuration.
2. Tablespace creation.
3. Database user creation and privileges.
4. Table creation and relationships.
5. Data loading.
6. PL/SQL procedures, functions, and packages.
7. Triggers and security implementation.
8. Testing and verification.

**Important:** Insert the exact SQL script filenames and execution commands from your completed project before submitting this README.

### Step 5: Run and Test the System

Run the implemented PL/SQL procedures and functions, verify the database records, test the security rules, and demonstrate the innovation connected to your own Oracle PDB.

### Security Note

Never upload database passwords or private connection credentials to GitHub. Use placeholders such as `<your_password>` in documentation.

## 19. Expected Benefits

E-WasteTrace Rwanda is expected to contribute to:

- Improved electronic waste registration and reporting.
- Better coordination of collection activities.
- Increased transparency in electronic waste tracking.
- Improved identification of suitable recovery options.
- Better information management and reporting.
- Increased awareness of responsible electronic waste disposal.
- Support for environmental protection in Rwanda.

## 20. Project References

1. Rwanda Environment Management Authority (REMA). *Study on E-wastes Status in Rwanda.*  
   https://www.rema.gov.rw/uploads/media/Study_on_E-wastes_status_in_Rwanda.pdf

2. International Telecommunication Union (ITU). *Rwanda E-Waste Country Information.*  
   https://www.itu.int/en/ITU-D/Environment/Pages/Priority-Areas/E-waste/Country%20Pages/Rwanda.aspx

Add any additional books, articles, documentation, and technical resources used in the project in APA format.

## 21. Project Author

- **Name:** Isimbi Queen
- **Project:** E-WasteTrace Rwanda
- **Course:** Database Development with PL/SQL
- **GitHub Repository:** https://github.com/isimbiqueen017/Isimbi_200252SEN155_E_WASTE

## Conclusion

E-WasteTrace Rwanda demonstrates how database technology can support responsible electronic waste management through digital registration, QR-based identification, tracking, and recovery recommendations.

By combining Oracle Database, SQL, and PL/SQL with an interactive innovation, the project aims to improve the management of electronic waste and contribute to a cleaner and safer environment in Rwanda.

Together, we can make electronic waste management smarter, more responsible, and more sustainable.

**♻️ Reduce E-Waste. Track Responsibly. Protect Our Environment.**
