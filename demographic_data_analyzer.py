import pandas as pd
def calculate_demographic_data(print_data=True):
    # Ler o arquivo de dados
    df = pd.read_csv('adult.data.csv')

    # 1. Quantas pessoas de cada raça?
    race_count = df['race'].value_counts()

    # 2. Qual a idade média dos homens?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Qual a porcentagem de pessoas que têm um diploma de Bacharel?
    percentage_bachelors = round((len(df[df['education'] == 'Bachelors']) / len(df)) * 100, 1)

    # 4. Porcentagem de pessoas com educação avançada (Bachelors, Masters ou Doctorate) que ganham >50K
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = df[higher_education & (df['salary'] == '>50K')]
    higher_education_rich_percentage = round((len(higher_education_rich) / len(df[higher_education])) * 100, 1)

    # 5. Porcentagem de pessoas sem educação avançada que ganham >50K
    lower_education = ~higher_education
    lower_education_rich = df[lower_education & (df['salary'] == '>50K')]
    lower_education_rich_percentage = round((len(lower_education_rich) / len(df[lower_education])) * 100, 1)

    # 6. Qual o número mínimo de horas que uma pessoa trabalha por semana?
    min_work_hours = df['hours-per-week'].min()

    # 7. Qual a porcentagem das pessoas que trabalham o número mínimo de horas por semana e ganham >50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round((len(num_min_workers[num_min_workers['salary'] == '>50K']) / len(num_min_workers)) * 100, 1)

    # 8. Qual país tem a maior porcentagem de pessoas que ganham >50K?
    country_salary_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_total_counts = df['native-country'].value_counts()
    highest_earning_country_percentage = round((country_salary_counts / country_total_counts * 100).max(), 1)
    highest_earning_country = (country_salary_counts / country_total_counts * 100).idxmax()

    # 9. Identificar a ocupação mais popular para aqueles que ganham >50K na Índia.
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].mode()[0]

    if print_data:
        print(f"Number of each race:\n{race_count}") 
        print(f"Average age of men: {average_age_men}")
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich_percentage}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich_percentage}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print(f"Country with highest percentage of rich: {highest_earning_country}")
        print(f"Highest rich percentage in country: {highest_earning_country_percentage}%")
        print(f"Top occupations in India: {top_IN_occupation}")

    return {
    'race_count': race_count,
    'average_age_men': average_age_men,
    'percentage_bachelors': percentage_bachelors,
    'higher_education_rich': higher_education_rich_percentage,
    'lower_education_rich': lower_education_rich_percentage,
    'min_work_hours': min_work_hours,
    'rich_percentage': rich_percentage,
    'highest_earning_country': highest_earning_country,
    'highest_earning_country_percentage': highest_earning_country_percentage,
    'top_IN_occupation': top_IN_occupation
}