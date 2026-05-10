## Project Overview
I am looking to buy a rental property in the greater Los Angeles area and want to create a system that can help me analyze potential properties. This system will consists of a variety of data sources, features, LLM agents, and an intuitive front end for ease of use. I am in the ideating stage and open to any and all suggestions.
I am going to list the initial project requirements below and we are going to have a conversation about the best way to implement these features. For the prototyping I'd like to use cheaper tools like the rapid api scrapers then we can migrate to better tools if need be. I want to incorporate LLM agents into this project

# Datasources
1. Current Listings
    a. Price
    b. Price History
    c. Days on market
    d. Property details (Bedrooms, Bathrooms, Square footage, etc)
    e. Property type (Single Family, Townhouse, Condo, etc)
    f. HOA fees (if applicable)
    g. Property tax
    h. Year Built
    i. Listing photos
    j. Listing URL
    k. description (from listing)
2. Recently Sold
    a. Price
    b. Price History
    c. Days on market
    d. Property details (Bedrooms, Bathrooms, Square footage, etc)
    e. Property type (Single Family, Townhouse, Condo, etc)
    f. HOA fees (if applicable)
    g. Property tax
    h. Year Built
    i. Listing photos
    j. Listing URL
    k. description (from listing)
3. Rental Listings
4. ZIllow, realtor.com, other price estimations

## Feature
**Expense and Investment Calculator**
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


A couple of the questions I have
1. Should I use collect data into a database every couple of days to not hit API limits. After each refresh the data gets wiped and replaced with a new set of data. I am only interested in the greater LA area, so that is the only area I will be collecting data for.
2. How much preporcessing is needed for the data sources so an LLM agent can understand. Im stuck on how much the LLM agent/agents will need to before they synthesize. Initially, I was thinking of supplying the agent with all the information for a listing. Basically all the information from the data sources but for mulitple properties that the user selects on the front end. THen i thought what if all the data sources  and features (expense calculator, investment calculator, etc) are tools that the agent can use. The agent could then select which tools to use based on the user's request. 