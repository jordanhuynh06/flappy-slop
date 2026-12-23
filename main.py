from genetic_algorithm import GeneticAlgorithm

ga = GeneticAlgorithm()

for i in range(100):
    print("Generation",ga.generation)
    ga.next_generation()