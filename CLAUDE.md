# Rental Property Analysis

## Project Overview
The purpose of this project is to create a system that can analyze rental properties based on a variety of factors. It will use a combination of web scraping, APIs, and AI agents to gather and analyze data about rental properties. It will then present the data in a way that is easy to understand and use via a streamlit dashboard. A lot of the architecture, tech stack, data sources, work flows and front end are still up for debate and I am open to change.


## Techstack
* **Language**: Python
* **Backend Framework**: FastAPI - Can wait
* **Frontend Framework**: Streamlit
* **Database**: PostgreSQL - Can wait
* **Data Handling**: Pandas
* **Agent Framework**: CrewAI
* **Data Sources**: Redfin, Zillow, Realtor.com, etc. (via APIs)

## Data Sources

1. Current Listings based on filters (Location, Property Type, Price Range, Configuration, etc)
    - LLM Agent might need to look at description to get bedroom/bathroom configuration
2. Recently Sold based on filters (Time Horizzon, Location, Property Type, Price Range, Configuration, etc)
3. Rental Listings based on filters (Location, Property Type, Price Range, Configuration, etc)
4. Price Hisotry per property
5. ZIllow, realtor.com, other price estimations
**Not a priority now**
6. Tax History per property
7. School ratings per property
8. Neighborhood data
9. Crime rate data

## Feature
**Expense Calculator**
Apart from the data this I see this as widget along the listing data that can be used to calculate the expenses of a property.
1. Mortage Payment
    - Down Payment
    - Interest Rate
    - Loan Term
2. Expenses
    - Property Tax
    - Homeowner's Insurance
    - PMI
    - HOA
    - Property Management
    - Vacancy
    - Maintenance
    - CapEx
3. Cashflow
4. Cash on Cash return
5. Cap Rate
6. ROI

## Agents
Agents to synethis data


## Starting Point
Lets start with Data sources 1: Current Listings and display it as a table or data frame on a streamlit ui. 