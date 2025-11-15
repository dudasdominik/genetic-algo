import json
import random

CAPACITY = 500


with open('items.json', 'r') as file:
    items = json.load(file)

N_ITEMS = len(items)

for item in items:
    item['weight'] = item['weight_dag']
    if item['value'] is None:
        item['value'] = 0

POP_SIZE = 80
N_GENERATIONS = 200
CROSS_RATE = 0.8
MUT_RATE = 0.02
TOURNAMENT_SIZE = 3

def random_individual():
    individual = []
    total_weight = 0
    print("Creating random individual...")

    available_indices = list(range(N_ITEMS))

    while True:
        possible = [
            idx for idx in available_indices
            if (total_weight + items[idx]['weight'] <= CAPACITY)
            and (idx not in individual)
        ]

        if not possible:
            break

        item_index = random.choice(possible)
        item = items[item_index]
        individual.append(item_index)
        total_weight += item['weight']
        print(f"Added item {item['item']} (Weight: {item['weight']}, Value: {item['value']}) to individual. Total weight: {total_weight} / {CAPACITY}")

    return individual

def fitness(individual):
    total_value = 0
    total_weight = 0
    for item_index in individual:
        item = items[item_index]
        total_value += item['value']
        total_weight += item['weight']
    if total_weight > CAPACITY:
        return 0
    return total_value

def tournament_selection(population):
    tournament = random.sample(population, TOURNAMENT_SIZE)
    tournament.sort(key=fitness, reverse=True)
    return tournament[0]

def crossover(parent1, parent2):
    if random.random() < CROSS_RATE:
        cut = random.randint(1, min(len(parent1), len(parent2)) - 1)
        child1 = parent1[:cut] + [item for item in parent2 if item not in parent1[:cut]]
        child2 = parent2[:cut] + [item for item in parent1 if item not in parent2[:cut]]
        return child1, child2
    else:
        return parent1[:], parent2[:]
    
def mutate(individual):
    for i in range(len(individual)):
        if random.random() < MUT_RATE:
            item_index = random.randint(0, N_ITEMS - 1)
            if item_index not in individual:
                individual[i] = item_index
    return individual

print(f"Initializing population of {POP_SIZE} individuals...")
population = [random_individual() for _ in range(POP_SIZE)]
print(f"Population initialized!")
best = None

print(f"\nStarting evolution for {N_GENERATIONS} generations...")
for generation in range(N_GENERATIONS):
    population.sort(key=fitness, reverse=True)
    if best is None or fitness(population[0]) > fitness(best):
        best = population[0]
        print(f"Generation {generation}: Best fitness = {fitness(best)}")
    elif generation % 20 == 0:
        print(f"Generation {generation}: Best fitness = {fitness(best)}")
    
    new_population = []
    while len(new_population) < POP_SIZE:
        parent1 = tournament_selection(population)
        parent2 = tournament_selection(population)
        child1, child2 = crossover(parent1, parent2)
        new_population.append(mutate(child1))
        if len(new_population) < POP_SIZE:
            new_population.append(mutate(child2))
    population = new_population

print(f"\nEvolution complete!")
best_value = fitness(best)
best_weight = sum(items[i]['weight'] for i in best)

print(f"\n{'='*50}")
print(f"FINAL RESULTS:")
print(f"{'='*50}")
print(f"Best individual: {best}")
print(f"Total value: {best_value}")
print(f"Total weight: {best_weight}")

for gene in best:
    item = items[gene]
    print(f"Item: {item['item']}, Weight: {item['weight']}, Value: {item['value']}")