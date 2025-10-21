import streamlit as st
import pandas as pd
import joblib
from tensorflow.keras.models import load_model

# Load model, scaler, columns
@st.cache_resource
def load_model_and_resources():
    model = load_model("pridicted_model.h5", compile=False)
    scaler = joblib.load("scaler.pkl")
    columns = joblib.load("columns.pkl")
    return model, scaler, columns

model, scaler, columns = load_model_and_resources()


# User Interface
st.title("⚡ Primary energy consumption per capita (kWh/person)")

Entity = st.selectbox(
    "🌎 Entity",
    [
        'Afghanistan', 'Albania', 'Algeria', 'Angola', 'Antigua and Barbuda',
        'Argentina', 'Armenia', 'Aruba', 'Australia', 'Austria', 'Azerbaijan',
        'Bahamas', 'Bahrain', 'Bangladesh', 'Barbados', 'Belarus', 'Belgium', 'Belize',
        'Benin', 'Bermuda', 'Bhutan', 'Bosnia and Herzegovina', 'Botswana', 'Brazil',
        'Bulgaria', 'Burkina Faso', 'Burundi', 'Cambodia', 'Cameroon', 'Canada',
        'Cayman Islands', 'Central African Republic', 'Chad', 'Chile', 'China',
        'Colombia', 'Comoros', 'Congo', 'Costa Rica', 'Croatia', 'Cuba', 'Cyprus',
        'Czechia', 'Denmark', 'Djibouti', 'Dominica', 'Dominican Republic', 'Ecuador',
        'Egypt', 'El Salvador', 'Equatorial Guinea', 'Eritrea', 'Estonia', 'Eswatini',
        'Ethiopia', 'Fiji', 'Finland', 'France', 'French Guiana', 'Gabon', 'Gambia',
        'Georgia', 'Germany', 'Ghana', 'Greece', 'Grenada', 'Guatemala', 'Guinea',
        'Guinea-Bissau', 'Guyana', 'Haiti', 'Honduras', 'Hungary', 'Iceland', 'India',
        'Indonesia', 'Iraq', 'Ireland', 'Israel', 'Italy', 'Jamaica', 'Japan', 'Jordan',
        'Kazakhstan', 'Kenya', 'Kiribati', 'Kuwait', 'Kyrgyzstan', 'Latvia', 'Lebanon',
        'Lesotho', 'Liberia', 'Libya', 'Lithuania', 'Luxembourg', 'Madagascar',
        'Malawi', 'Malaysia', 'Maldives', 'Mali', 'Malta', 'Mauritania', 'Mauritius',
        'Mexico', 'Mongolia', 'Montenegro', 'Morocco', 'Mozambique', 'Myanmar',
        'Namibia', 'Nauru', 'Nepal', 'Netherlands', 'New Caledonia', 'New Zealand',
        'Nicaragua', 'Niger', 'Nigeria', 'North Macedonia', 'Norway', 'Oman',
        'Pakistan', 'Panama', 'Papua New Guinea', 'Paraguay', 'Peru', 'Philippines',
        'Poland', 'Portugal', 'Puerto Rico', 'Qatar', 'Romania', 'Rwanda',
        'Saint Kitts and Nevis', 'Saint Lucia', 'Saint Vincent and the Grenadines',
        'Samoa', 'Sao Tome and Principe', 'Saudi Arabia', 'Senegal', 'Serbia',
        'Seychelles', 'Sierra Leone', 'Singapore', 'Slovakia', 'Slovenia',
        'Solomon Islands', 'Somalia', 'South Africa', 'South Sudan', 'Spain',
        'Sri Lanka', 'Sudan', 'Suriname', 'Sweden', 'Switzerland', 'Tajikistan',
        'Thailand', 'Togo', 'Tonga', 'Trinidad and Tobago', 'Tunisia', 'Turkey',
        'Turkmenistan', 'Tuvalu', 'Uganda', 'Ukraine', 'United Arab Emirates',
        'United Kingdom', 'United States', 'Uruguay', 'Uzbekistan', 'Vanuatu', 'Yemen',
        'Zambia', 'Zimbabwe'
    ]
)


age = st.slider(
    "🔋 year",
    min_value=2000,
    max_value=2020,
    value=2010,
    step=1
)


Access_to_electricity = st.number_input(
    "⚡ Access to electricity (% of population)",
    min_value=0.1,
    max_value=100.0,
    value=79.0,
    step=0.1
)

Access_to_clean_fuels = st.number_input(
    "🔥 Access to clean fuels for cooking",
    min_value=0.1,
    max_value=100.0,
    value=63.2,
    step=0.1
)

Renewable_electricity_generating_capacity_per_capita = st.number_input(
    "💨 Renewable-electricity-generating-capacity-per-capita",
    min_value=0.0,
    max_value=10000.0,
    value=113.2,
    step=0.1
)

Financial_flows_to_developing_countries = st.number_input(
    "💰 Financial flows to developing countries (US $)",
    min_value=0,
    max_value=1000000000,
    value=500000,
    step=10000
)

Renewable_energy_share_in_the_total_final_energy_consumption = st.number_input(
    "🌿 Renewable energy share in the total final energy consumption (%)",
    min_value=0.1,
    max_value=100.0,
    value=32.7,
    step=0.1
)

Electricity_from_fossil_fuels = st.number_input(
    "🏭 Electricity from fossil fuels (TWh)",
    min_value=0.0,
    max_value=100000.0,
    value=70.4,
    step=0.1
)

Electricity_from_nuclear = st.number_input(
    "☢️ Electricity from nuclear (TWh)",
    min_value=0.0,
    max_value=100000.0,
    value=13.5,
    step=0.1
)

Electricity_from_renewables = st.number_input(
    "🌞 Electricity from renewables (TWh)",
    min_value=0.0,
    max_value=100000.0,
    value=24.0,
    step=0.1
)

Low_carbon_electricity = st.number_input(
    "💡 Low-carbon electricity (% electricity)",
    min_value=0.1,
    max_value=100.0,
    value=36.8,
    step=0.1
)

# Primary_energy_consumption_per_capita = st.number_input(
#     "⚙Primary energy consumption per capita (kWh/person)",
#     min_value=0.0,
#     max_value=1000000.0,
#     value=25744.0,
#     step=0.1
# )

Energy_intensity_level_of_primary_energy = st.number_input(
    "⚙️ Energy intensity level of primary energy (MJ/$2017 PPP GDP)",
    min_value=0.1,
    max_value=100.0,
    value=5.3,
    step=0.1
)

Value_co2_emissions_kt_by_country = st.number_input(
    "🌫️ Value_co2_emissions_kt_by_country",
    min_value=0.1,
    max_value=1000000.0,
    value=12345.6,
    step=0.1
)

Renewables_percent_equivalent_primary_energy = st.number_input(
    "🌍 Renewables (% equivalent primary energy)",
    min_value=0.1,
    max_value=100.0,
    value=12.0,
    step=0.1
)

gdp_growth = st.number_input(
    "📈 gdp_growth",
    min_value=0.1,
    max_value=1000.0,
    value=3.5,
    step=0.1
)

gdp_per_capita = st.number_input(
    "💵 gdp_per_capita",
    min_value=0.1,
    max_value=1000000.0,
    value=13283.8,
    step=0.1
)

Density = st.number_input(
    "🏙️ Density (P/Km2)",
    min_value=0,
    max_value=100000,
    value=52,
    step=1
)

Land_Area = st.number_input(
    "🗺️ Land Area (Km2)",
    min_value=0.1,
    max_value=100000000.0,
    value=114500.0,
    step=0.1
)

Latitude = st.number_input(
    "🧭 Latitude",
    min_value=-90.0,
    max_value=90.0,
    value=18.3,
    step=0.1
)

Longitude = st.number_input(
    "🧭 Longitude",
    min_value=-180.0,
    max_value=180.0,
    value=14.9,
    step=0.1
)

#====================================
# Preprocessing
def preprocess_input(
    Entity,
    age,
    Access_to_electricity,
    Access_to_clean_fuels,
    Renewable_electricity_generating_capacity_per_capita,
    Financial_flows_to_developing_countries,
    Renewable_energy_share_in_the_total_final_energy_consumption,
    Electricity_from_fossil_fuels,
    Electricity_from_nuclear,
    Electricity_from_renewables,
    Low_carbon_electricity,
    #Primary_energy_consumption_per_capita,
    Energy_intensity_level_of_primary_energy,
    Value_co2_emissions_kt_by_country,
    Renewables_percent_equivalent_primary_energy,
    gdp_growth,
    gdp_per_capita,
    Density,
    Land_Area,
    Latitude,
    Longitude,
    scaler,
    columns
):
    current_year = 2025
    # Створення DataFrame із введених користувачем значень
    df = pd.DataFrame({
        "Entity": [Entity],
        "Age": [current_year - age],
        "Access to electricity (% of population)": [Access_to_electricity],
        "Access to clean fuels for cooking": [Access_to_clean_fuels],
        "Renewable-electricity-generating-capacity-per-capita": [Renewable_electricity_generating_capacity_per_capita],
        "Financial flows to developing countries (US $)": [Financial_flows_to_developing_countries],
        "Renewable energy share in the total final energy consumption (%)": [Renewable_energy_share_in_the_total_final_energy_consumption],
        "Electricity from fossil fuels (TWh)": [Electricity_from_fossil_fuels],
        "Electricity from nuclear (TWh)": [Electricity_from_nuclear],
        "Electricity from renewables (TWh)": [Electricity_from_renewables],
        "Low-carbon electricity (% electricity)": [Low_carbon_electricity],
        #"Primary energy consumption per capita (kWh/person)": [Primary_energy_consumption_per_capita],
        "Energy intensity level of primary energy (MJ/$2017 PPP GDP)": [Energy_intensity_level_of_primary_energy],
        "Value_co2_emissions_kt_by_country": [Value_co2_emissions_kt_by_country],
        "Renewables (% equivalent primary energy)": [Renewables_percent_equivalent_primary_energy],
        "gdp_growth": [gdp_growth],
        "gdp_per_capita": [gdp_per_capita],
        "Density\\n(P/Km2)": [Density],
        "Land Area(Km2)": [Land_Area],
        "Latitude": [Latitude],
        "Longitude": [Longitude]
    })

    # One-hot encoding для Entity
    df = pd.get_dummies(df, columns=['Entity'], dtype=int)

    # Додавання відсутніх колонок (якщо модель тренувалася з ширшим набором)
    for col in columns:
        if col not in df.columns:
            df[col] = 0

    # Переставляємо колонки, щоб збігалися з тренувальними
    df = df[columns]

    # Масштабуємо лише числові значення (ті, що були при навчанні)
    numeric_cols = [
        "Access to electricity (% of population)",
        "Access to clean fuels for cooking",
        "Renewable-electricity-generating-capacity-per-capita",
        "Financial flows to developing countries (US $)",
        "Renewable energy share in the total final energy consumption (%)",
        "Electricity from fossil fuels (TWh)",
        "Electricity from nuclear (TWh)",
        "Electricity from renewables (TWh)",
        "Low-carbon electricity (% electricity)",
        #"Primary energy consumption per capita (kWh/person)",
        "Energy intensity level of primary energy (MJ/$2017 PPP GDP)",
        "Value_co2_emissions_kt_by_country",
        "Renewables (% equivalent primary energy)",
        "gdp_growth",
        "gdp_per_capita",
        "Density\\n(P/Km2)",
        "Land Area(Km2)",
        "Latitude",
        "Longitude"
    ]

    df[numeric_cols] = scaler.transform(df[numeric_cols])

    return df


#====================================
# Prediction
if st.button("🔮 Predict Primary Energy Consumption"):
    input_data = preprocess_input(
        Entity,
        age,
        Access_to_electricity,
        Access_to_clean_fuels,
        Renewable_electricity_generating_capacity_per_capita,
        Financial_flows_to_developing_countries,
        Renewable_energy_share_in_the_total_final_energy_consumption,
        Electricity_from_fossil_fuels,
        Electricity_from_nuclear,
        Electricity_from_renewables,
        Low_carbon_electricity,
        #Primary_energy_consumption_per_capita,
        Energy_intensity_level_of_primary_energy,
        Value_co2_emissions_kt_by_country,
        Renewables_percent_equivalent_primary_energy,
        gdp_growth,
        gdp_per_capita,
        Density,
        Land_Area,
        Latitude,
        Longitude,
        scaler,
        columns
    )

    pred = model.predict(input_data)
    st.success(f"🌍 Predicted Primary Energy Consumption per Capita: {pred[0][0]:,.2f} kWh/person")
