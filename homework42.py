import numpy as np

countries = ["Country A", "Country B", "Country C", "Country D"]
editions = ["Games 1", "Games 2", "Games 3"]

medals = np.array([
    [12, 15, 14],
    [8,  10,  9],
    [20, 18, 22],
    [5,   7,  6]
])

print("Shape:", medals.shape)

total_per_country = np.sum(medals, axis=1)
mean_per_edition = np.mean(medals, axis=0)
std_per_country = np.std(medals, axis=1)

print("Total per country:", total_per_country)
print("Mean per edition:", mean_per_edition)
print("Std per country:", std_per_country)

best_idx_per_edition = np.argmax(medals, axis=0)
best_countries = [countries[i] for i in best_idx_per_edition]

worst_overall_idx = np.argmin(total_per_country)
worst_country = countries[worst_overall_idx]

print("Best country per edition:", best_countries)
print("Lowest total country:", worst_country)

high_performers_mask = medals[:, 1] >= 15
high_performers = [countries[i] for i in np.where(high_performers_mask)[0]]

rank_desc_idx = np.argsort(medals[:, 1])[::-1]
ranked_games_2 = [(countries[i], int(medals[i, 1])) for i in rank_desc_idx]

print("Countries with >= 15 medals in Games 2:", high_performers)
print("Ranked Games 2:", ranked_games_2)

flattened_medals = medals.ravel()
p25, p50, p75 = np.percentile(flattened_medals, [25, 50, 75])

print("Percentiles (25th, 50th, 75th):", p25, p50, p75)

weights = np.array([0.2, 0.3, 0.5])
predicted_next = np.average(medals, axis=1, weights=weights)

for country, pred in zip(countries, predicted_next):
    print(f"{country} predicted next: {pred:.2f}")