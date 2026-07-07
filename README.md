# 📊 Netflix Data Analysis using Python

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-black?style=for-the-badge\&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-blue?style=for-the-badge\&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-green?style=for-the-badge)

**Exploratory Data Analysis (EDA) of the Netflix Titles Dataset using Python**

</div>

---

## 📖 Project Overview

This project explores the **Netflix Titles Dataset** using **Python** and popular data analysis libraries. The objective is to extract meaningful insights from Netflix's content catalog through data cleaning, statistical analysis, and data visualization.

The project analyzes the distribution of Movies and TV Shows, content ratings, production countries, genres, release trends, and other important characteristics of Netflix's content library.

---

## 🎯 Objectives

* Explore and understand the Netflix dataset.
* Perform data cleaning and missing value analysis.
* Compare Movies and TV Shows.
* Analyze Netflix content ratings.
* Identify the top content-producing countries.
* Discover the most popular genres.
* Study content release trends over the years.
* Create meaningful visualizations for better understanding.

---

## 📂 Dataset Information

| Feature       | Details                |
| ------------- | ---------------------- |
| Dataset       | Netflix Titles Dataset |
| File Format   | CSV                    |
| Records       | 8,800+                 |
| Features      | 12 Columns             |
| Analysis Tool | Python                 |

The dataset contains information about Netflix titles including:

* Title
* Type (Movie / TV Show)
* Director
* Cast
* Country
* Date Added
* Release Year
* Rating
* Duration
* Genre
* Description

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## 📚 Python Concepts Used

* Data Loading
* Data Cleaning
* Missing Value Analysis
* Filtering
* GroupBy Operations
* Value Counts
* Sorting
* Conditional Analysis
* Data Visualization

---

## 📊 Analysis Performed

### ✔ Dataset Overview

* Number of rows and columns
* Missing value analysis
* Dataset structure

### ✔ Content Analysis

* Total Movies
* Total TV Shows
* Percentage of Movies vs TV Shows

### ✔ Rating Analysis

* Most common ratings
* TV-MA content
* TV-14 content

### ✔ Country Analysis

* Top 10 countries producing Netflix content

### ✔ Genre Analysis

* Most popular genres
* Genre trends over time

### ✔ Release Year Analysis

* Number of titles released each year
* Release trend visualization

### ✔ Country vs Genre Analysis

* Top genres produced by each country

---

## 📈 Visualizations

The project includes the following visualizations:

* Movies vs TV Shows
* Top 10 Countries
* Netflix Rating Distribution
* Top Genres
* Release Year Trend
* Genre Trends Over Time

> **Screenshots**

### Movies vs TV Shows

![Movies vs TV Shows](images/movies_vs_tvshows.png)

---

### Top 10 Countries

![Top Countries](images/top_10_countries.png)

---

### Rating Distribution

![Rating Distribution](images/rating_distribution.png)

---

### Top Genres

![Top Genres](images/top_genres.png)

---

### Release Year Trend

![Release Year Trend](images/release_year_trend.png)

---

### Genre Trends

![Genre Trends](images/genre_trends.png)

---

## 🔍 Key Insights

* Movies represent the majority of Netflix's content library.
* TV-MA is the most common content rating.
* The United States produces the largest amount of Netflix content.
* Drama is among the most popular genres.
* Netflix experienced significant growth in content releases after 2015.
* Several titles have missing information for directors and countries.

---

## 📁 Project Structure

```text
Netflix-EDA/
│
├── data/
│   └── netflix_titles.csv
│
├── images/
│   ├── movies_vs_tvshows.png
│   ├── top_10_countries.png
│   ├── rating_distribution.png
│   ├── top_genres.png
│   ├── release_year_trend.png
│   └── genre_trends.png
│
├── src/
│   └── netflix_eda.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Netflix-EDA.git
```

### Move into the project directory

```bash
cd Netflix-EDA
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the project

```bash
python src/netflix_eda.py
```

---

## 📦 Requirements

```
numpy
pandas
matplotlib
seaborn
```

---

## 🚀 Future Improvements

* Interactive Streamlit Dashboard
* Power BI Dashboard
* Tableau Dashboard
* SQL Integration
* Machine Learning Recommendation System
* Interactive Visualizations using Plotly

---

## 💡 Skills Demonstrated

* Exploratory Data Analysis (EDA)
* Data Cleaning
* Data Visualization
* Python Programming
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Git & GitHub

---

## 👨‍💻 Author

**Vansh Dhiman**

If you found this project useful, feel free to ⭐ the repository.

---

## 📄 License

This project is licensed under the MIT License.
