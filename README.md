# ScoreSense — Student Performance Analytics

**Turning academic marks into actionable insights.**

ScoreSense is an interactive Python web application that brings student record management, academic reporting, statistical analysis, data visualization, and machine learning together in one place. It helps educators explore academic performance, recognize learning patterns, track progress, and identify students who may benefit from additional support.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## 🎥 Application Demonstration

**[▶ Watch or download the ScoreSense demo (MP4)](./ScoreSense_Project_Demo.mp4)**

The approximately one-minute screen recording showcases the actual application, including the overview dashboard, student record management, CSV import, term-by-term progress, individual student comparison, what-if analysis, the class leaderboard, subject statistics, the mark heatmap, the academic support planner, and K-Means learning groups. On-screen captions explain each major feature, so the video can be viewed without sound.

<!-- Optional: after uploading the video as a GitHub attachment, paste the generated attachment URL on its own line here to display an inline player where supported. Keep the relative MP4 link above as a fallback if you also upload the video to the repository. -->

## 📑 Contents

- [Project overview](#project-overview)
- [Problem statement](#problem-statement)
- [Project objectives](#project-objectives)
- [Key features](#key-features)
- [Analytical methodology](#analytical-methodology)
- [Grading and calculations](#grading-and-calculations)
- [Machine learning implementation](#machine-learning-implementation)
- [Technology stack](#technology-stack)
- [System architecture](#system-architecture)
- [Project structure](#project-structure)
- [Installation and usage](#installation-and-usage)
- [Dataset and data management](#dataset-and-data-management)
- [Testing](#testing)
- [Educational and analytical value](#educational-and-analytical-value)
- [Limitations and data privacy](#limitations-and-data-privacy)
- [Future enhancements](#future-enhancements)
- [Developer](#developer)

## Project overview

ScoreSense is an educational analytics project designed to convert raw examination results into meaningful information about student and class performance.

The application provides a central interface for managing marks and exploring academic results across Mathematics, Statistics, and Programming. Rather than relying only on tables of raw marks, users can interact with dashboards, compare subject and student performance, analyze changes across academic terms, and explore possible improvements through a what-if simulator.

The project integrates data management, descriptive and comparative analytics, trend analysis, scenario analysis, and unsupervised machine learning. It demonstrates how business analytics principles can be applied to a real-world educational decision-making context.

## Problem statement

Managing examination results manually or through multiple spreadsheets can make it difficult to identify patterns and consistently evaluate academic performance. Common challenges include:

- Repeated manual calculations of totals, averages, grades, and ranks.
- Difficulty identifying students who may need academic assistance.
- Limited visibility into differences in subject performance.
- Difficulty monitoring academic improvement or decline across terms.
- Time-consuming preparation of class and individual reports.
- Limited opportunities to explore similar learning patterns among students.

ScoreSense addresses these challenges by providing an integrated and interactive analytics application.

## Project objectives

- Automate academic performance calculations and grading.
- Organize student records and term-wise marks in a structured database.
- Present key performance indicators and interactive visualizations.
- Identify subject-level strengths, weaknesses, and students requiring support.
- Compare individual and class-level academic performance.
- Monitor student progress across academic terms.
- Apply K-Means clustering to discover groups with similar marks.
- Provide downloadable data for further analysis and reporting.

## Key features

### 1. Overview dashboard

The dashboard summarizes the latest available results for each student.

- Total number of students, class average, pass rate, and pass/fail counts.
- Recognition of the highest-ranked student.
- Interactive grade distribution chart.
- Subject-wise average marks displayed in a bar chart.

This gives educators a quick overview of the class and helps them decide which areas merit deeper investigation.

### 2. Student management and CSV import

The application provides a dedicated student management interface.

- Add new student records and enter marks for a selected term.
- Edit existing student information and term-specific examination results.
- Delete records with a confirmation step.
- Search the student list by name or student ID.
- Import academic records from CSV files.
- Store student details and marks in a local SQLite database.

Marks are validated to ensure they are within the permitted range, and student IDs and term values are validated when saving data.

### 3. Academic progress tracking

The progress page compares each student's latest two recorded terms.

- Identify improved, declined, and unchanged results.
- Measure the change in average marks between terms.
- Display the largest change in the recorded results.
- Visualize changes using a horizontal bar chart.
- Explore individual subject trends using interactive line charts.

Students need at least two recorded terms to appear in term-to-term comparisons.

### 4. Student profiles and performance comparison

The individual profile presents a student's current average, grade, pass/fail status, and class rank. An interactive radar chart shows subject-level performance and allows comparison with another student.

The feature makes it easier to recognize strengths and weaknesses that may not be apparent from an overall average alone.

### 5. What-if simulator

Users can adjust hypothetical subject marks with interactive sliders to explore possible outcomes.

The application recalculates the student's average, overall grade, and pass/fail result without changing the original database records.

This is an example of scenario analysis, which can support academic target-setting and help users understand how improvements in individual subjects could affect overall results.

### 6. Class analytics and leaderboard

The class analytics page provides a broader view of academic performance.

- Leaderboard ranked by students' latest available average marks.
- Subject-wise average, highest, and lowest marks.
- Subject-wise pass rates.
- Identification of the strongest and weakest subjects by average.
- Color-coded mark heatmap to compare performance across students and subjects.

### 7. Academic support planner

The support planner highlights students and subjects that may require further attention.

- Identifies subject marks below the minimum pass threshold.
- Calculates the additional marks required to pass each failed subject.
- Identifies passing students within five average marks of the next grade.

These outputs are decision-support indicators, not automatic judgments about student ability or learning needs.

### 8. K-Means learning groups

ScoreSense groups students with similar subject-mark patterns using an unsupervised machine learning algorithm.

- Three groups based on the current marks in the supported subjects.
- Interactive three-dimensional scatter plot.
- Subject-wise mean marks for each group.
- Groups ordered by their average academic performance.

The groups can inform further exploration and differentiated academic support, but they do not predict future results.

### 9. Report generation

Users can download class-level and individual student reports in CSV format for additional analysis in tools such as Excel or other data analytics applications.

## Analytical methodology

| Technique | How ScoreSense applies it |
| --- | --- |
| Descriptive analytics | Summarizes marks, class averages, grades, and pass rates. |
| Comparative analytics | Compares students, subjects, and learning groups. |
| Trend analysis | Evaluates changes across recorded academic terms. |
| Scenario analysis | Explores hypothetical outcomes using the what-if simulator. |
| Cluster analysis | Discovers similar patterns in subject marks using K-Means. |
| Data visualization | Communicates insights through dashboards, radar charts, heatmaps, and other interactive charts. |

### Analysis workflow

1. Collect or import student IDs, names, terms, and examination marks.
2. Validate the input data and save it to SQLite.
3. Retrieve the latest available academic results or historical term records.
4. Calculate performance indicators and statistical summaries.
5. Visualize the results and identify patterns.
6. Export reports or use the insights to inform academic support decisions.

## Grading and calculations

The default grading rules are defined in `config.py`.

| Grade | Mark range |
| --- | --- |
| A | 75–100 |
| B | 65 to below 75 |
| C | 50 to below 65 |
| S | 35 to below 50 |
| F | Below 35 |

**Important:** a student must achieve at least 35 marks in every subject to pass. If any subject is below the pass threshold, the overall grade is F, even if the average exceeds 35.

| Metric | Calculation |
| --- | --- |
| Total marks | Sum of Mathematics, Statistics, and Programming marks |
| Average | Total marks divided by the number of subjects |
| Class average | Mean of individual student averages |
| Class pass rate | Passing students divided by total students × 100 |
| Subject pass rate | Students passing a particular subject divided by total students × 100 |
| Rank | Descending order of student averages; tied averages share the minimum rank |
| Term progress | Latest recorded term average minus previous recorded term average |
| Marks required to pass | 35 minus the current subject mark, when the mark is below 35 |

**Example:** A student with marks of 80, 30, and 75 obtains a total of 185 and an average of 61.67. Although the average is above 35, the overall result is FAIL and the overall grade is F because one subject is below the minimum pass mark.

The grading thresholds and subjects can be configured in the source code. Changing the subject list may also require adjusting the dataset and the three-dimensional clustering visualization.

## Machine learning implementation

ScoreSense uses K-Means clustering from scikit-learn to identify students with similar academic mark patterns. K-Means is an unsupervised learning algorithm: it groups observations without requiring labeled examples.

**Input features:**

- Mathematics marks
- Statistics marks
- Programming marks

**Implementation details:**

- Default number of clusters: 3
- Initialization runs: 10
- Random seed: 42 for reproducibility

The algorithm assigns students to groups based on similarities in their subject marks. The application orders the resulting groups by their average performance and presents a 3D visualization and group-level subject averages. It requires at least three students with three distinct subject-mark patterns before forming the three groups.

**Scope:** This implementation is exploratory cluster analysis. It is not a predictive model, and the clusters should not be used as definitive measures of ability.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Core programming language and analytics logic |
| Streamlit | Interactive web interface |
| Pandas | Data transformation, calculations, and statistical summaries |
| Plotly | Interactive charts and three-dimensional visualizations |
| Scikit-learn | Unsupervised K-Means clustering |
| SQLite | Local relational database and record persistence |
| Pytest | Automated analytical and database tests |
| Git & GitHub | Version control and project documentation |
| Visual Studio Code | Development environment |

## System architecture

The application uses a modular structure that separates the interface, analytics, database operations, and configuration.

```mermaid
flowchart TD
    A[Student marks and CSV input] --> B[Streamlit interface]
    B --> C[Validation and database operations]
    C <--> D[(SQLite database)]
    D --> E[Python and Pandas analytics]
    E --> F[Plotly dashboards and reports]
    E --> G[Scikit-learn K-Means]
    G --> F
    H[Configuration and grading rules] --> E
    H --> C
```

Each module has a specific responsibility, making the calculations easier to test and the application easier to maintain.

## Project structure

```text
ScoreSense-Student-Performance-Analytics/
├── app.py                         # Main Streamlit application
├── analytics.py                   # Calculations and machine learning
├── database.py                    # SQLite operations
├── config.py                      # Subjects, grading and settings
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
├── ScoreSense_Project_Demo.mp4    # Application demonstration
├── .gitignore
├── .streamlit/
│   └── config.toml                # Streamlit theme configuration
├── assets/
│   └── banner.svg                 # Application banner
├── data/
│   └── sample_students.csv        # Sample student records
└── tests/
    └── test_analytics.py           # Automated tests
```

## Installation and usage

### Prerequisites

- Python (a version compatible with the dependencies in `requirements.txt`; Python 3.11 is a practical choice).
- Git, if cloning the repository.

### 1. Clone the repository

```bash
git clone https://github.com/weerasooriyadananjali-gif/ScoreSense-Student-Performance-Analytics.git
cd ScoreSense-Student-Performance-Analytics
```

Alternatively, download the source code from GitHub and extract it into a local folder.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install the project dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

From the project folder, run:

```bash
python -m streamlit run app.py
```

The application opens in a web browser. The default local address is [http://localhost:8501](http://localhost:8501).

### 5. Explore the application

1. Start with the **Load demo data** option on the overview page when the database is empty, or import the sample CSV on the Students page.
2. Explore the overview dashboard and class analytics.
3. Select individual students for comparison and what-if analysis.
4. Review academic progress and learning groups.
5. Download a class or student CSV report.

## Dataset and data management

The project includes a sample dataset at `data/sample_students.csv`.

| Field | Description |
| --- | --- |
| id | Unique student identifier |
| name | Student name |
| term | Academic term (Term 1, Term 2 or Term 3) |
| Mathematics | Mathematics marks, from 0 to 100 |
| Statistics | Statistics marks, from 0 to 100 |
| Programming | Programming marks, from 0 to 100 |

Example CSV structure:

```csv
id,name,term,Mathematics,Statistics,Programming
DEMO01,Example Student,Term 1,75,68,82
DEMO01,Example Student,Term 2,80,72,85
```

SQLite stores student records and subject-level marks in separate tables. A student can have records for multiple terms. The application creates its local database at `data/scores.db` when needed; database files are excluded by the project's `.gitignore`.

The overview, profile, leaderboard, and support planner use each student's latest complete term record. Therefore, latest results may belong to different academic terms if students have different recorded histories.

## Testing

The project includes automated tests for:

- Grade boundaries.
- Overall fail status when an individual subject is failed.
- Database record creation, updating, and deletion.
- Academic progress calculations.

Run the tests from the project folder:

```bash
python -m pytest
```

## Educational and analytical value

ScoreSense illustrates the connection between data analytics and decision-making in the education sector. The application can help users:

- Reduce repetitive manual calculations.
- Understand class and subject-level performance.
- Identify academic areas that may benefit from additional attention.
- Explore changes in student performance over time.
- Use visual evidence to support informed academic planning.
- Export structured information for further reporting.

From a business analytics perspective, the project demonstrates requirements-oriented problem solving, KPI design, data management, descriptive analytics, visualization, scenario analysis, and the application of unsupervised machine learning.

## Limitations and data privacy

- This application is intended as an educational analytics and portfolio project, not a production student information system.
- Only fictional or properly anonymized student records should be used in a public demonstration. Do not publish real student names, grades, personal details, or database files.
- The current application uses local SQLite storage and does not have authentication or role-based access controls.
- A public hosted version would need suitable user access controls, privacy protections, and persistent storage. Visitors may share the same data depending on the hosting setup.
- K-Means groups existing marks; it does not predict future student performance or establish why a student may be struggling.
- The current analysis supports three configured subjects. Broader class, subject, and curriculum support would require additional implementation.

## Future enhancements

Potential future development includes:

- User authentication and role-based access for authorized educators.
- More flexible subject, class, and examination configuration.
- Advanced dashboard filters and academic term selection.
- Improved data import validation and error reporting.
- PDF and Excel report generation.
- Secure persistent cloud database integration.
- Additional analytical methods, with appropriate validation and privacy safeguards.
- Deployment of a public demo using fictional data only.

## Developer

**GitHub:** [weerasooriyadananjali-gif](https://github.com/weerasooriyadananjali-gif)

Undergraduate project in Data Science and Business Analytics, with a focus on applying data analysis, visualization, and machine learning to practical decision-making.

---

If this project is useful or interesting to you, consider starring the repository.

**ScoreSense — Every mark tells a story. See yours grow.**
