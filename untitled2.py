
import pandas as pd
import matplotlib.pyplot as plt

# Download datasets directly
confirmed_url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv"

recovered_url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_recovered_global.csv"

deaths_url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_deaths_global.csv"

# Load datasets directly from internet
confirmed = pd.read_csv(confirmed_url)
recovered = pd.read_csv(recovered_url)
deaths = pd.read_csv(deaths_url)

print("All datasets loaded successfully!")

# Check dataset dimensions
print("Confirmed:", confirmed.shape)
print("Recovered:", recovered.shape)
print("Deaths:", deaths.shape)

# Filter India
india = confirmed[
    confirmed["Country/Region"] == "India"
]

print("\nIndia COVID-19 Data:")
print(india.head())


# Get date columns
date_columns = confirmed.columns[4:]

# Select India's records
india_confirmed = confirmed[
    confirmed["Country/Region"] == "India"
]

# Calculate total confirmed cases
cases = india_confirmed[date_columns].apply(
    pd.to_numeric, errors="coerce"
).sum()

# Create graph
plt.figure(figsize=(12, 6))

plt.plot(
    pd.to_datetime(date_columns),
    cases,
    color="blue",
    label="Confirmed Cases"
)

plt.title("COVID-19 Confirmed Cases in India")
plt.xlabel("Date")
plt.ylabel("Number of Cases")

plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Save graph
plt.savefig("confirmed_cases_india.png")

# Display graph
plt.show()



# Select India's recovered cases
india_recovered = recovered[
    recovered["Country/Region"] == "India"
]

# Select India's death cases
india_deaths = deaths[
    deaths["Country/Region"] == "India"
]

# Calculate total recovered cases
recovered_cases = india_recovered[date_columns].apply(
    pd.to_numeric, errors="coerce"
).sum()

# Calculate total deaths
death_cases = india_deaths[date_columns].apply(
    pd.to_numeric, errors="coerce"
).sum()

# Create comparison graph
plt.figure(figsize=(12, 6))

plt.plot(
    pd.to_datetime(date_columns),
    recovered_cases,
    color="green",
    label="Recovered Cases"
)

plt.plot(
    pd.to_datetime(date_columns),
    death_cases,
    color="red",
    label="Deaths"
)

plt.title("COVID-19 Recovered Cases vs Deaths in India")
plt.xlabel("Date")
plt.ylabel("Number of Cases")

plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Save graph
plt.savefig("recovered_vs_deaths.png")

# Display graph
plt.show()

#Display dataset
print("\nCOVID-19 DATASET")
print(confirmed.head(10))