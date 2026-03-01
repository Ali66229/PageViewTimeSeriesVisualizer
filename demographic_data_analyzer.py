# demographic_data_analyzer.py
import pandas as pd
import numpy as np

def calculate_demographic_data(print_data=True):
    # Load dataset
    df = pd.read_csv("adult.data.csv", header=None)
    
    # Assign proper column names
    df.columns = [
        'age', 'workclass', 'fnlwgt', 'education', 'education-num', 'marital-status',
        'occupation', 'relationship', 'race', 'sex', 'capital-gain', 'capital-loss',
        'hours-per-week', 'native-country', 'salary'
    ]
    
    # Strip strings to remove whitespace
    for col in df.select_dtypes(include='object'):
        df[col] = df[col].str.strip()

    # Race count
    race_count = df['race'].value_counts().to_dict()  # Convert Series to dict for test

    # Average age of men
    average_age_men = round(df[df['sex']=='Male']['age'].mean(), 1)

    # Percentage with Bachelors
    percentage_bachelors = round(100 * (df['education']=='Bachelors').mean(), 1)

    # Higher education and lower education
    higher_education = ['Bachelors', 'Masters', 'Doctorate']
    lower_education = df[~df['education'].isin(higher_education)]

    higher_edu_rich = df[df['education'].isin(higher_education) & (df['salary']=='>50K')]
    lower_edu_rich = df[~df['education'].isin(higher_education) & (df['salary']=='>50K')]

    higher_education_rich = round(100 * len(higher_edu_rich) / len(df[df['education'].isin(higher_education)]), 1)
    lower_education_rich = round(100 * len(lower_edu_rich) / len(lower_education), 1)

    # Min work hours
    min_work_hours = int(df['hours-per-week'].min())

    # Rich percentage among min hours
    min_hours_rich = df[(df['hours-per-week']==min_work_hours) & (df['salary']=='>50K')]
    rich_percentage_min_hours = round(100 * len(min_hours_rich) / len(df[df['hours-per-week']==min_work_hours]), 1)

    # Country with highest % of >50K earners
    country_salary = df.groupby('native-country')['salary'].apply(lambda x: (x=='>50K').mean()*100)
    highest_earning_country = country_salary.idxmax()
    highest_earning_country_percentage = round(country_salary.max(), 1)

    # Top occupation in India for >50K
    top_IN_occupation = df[(df['native-country']=='India') & (df['salary']=='>50K')]['occupation'].mode()[0]

    # Prepare results dictionary
    results = {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage_min_hours': rich_percentage_min_hours,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }

    if print_data:
        print("Race count:\n", pd.Series(race_count))
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors:", percentage_bachelors)
        print("Higher education rich:", higher_education_rich)
        print("Lower education rich:", lower_education_rich)
        print("Min work hours:", min_work_hours)
        print("Percentage rich among min hours:", rich_percentage_min_hours)
        print("Highest earning country:", highest_earning_country)
        print("Highest earning country percentage:", highest_earning_country_percentage)
        print("Top occupation in India:", top_IN_occupation)

    return results