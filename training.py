from genetic_algorithm import GeneticAlgorithm
import pickle

with open("data.pkl","rb") as file:
    if file.read() == "":
        ga = GeneticAlgorithm()
    else:
        with open("data.pkl", "rb") as file:
            parent_1, parent_2 = pickle.load(file)
        ga = GeneticAlgorithm(parent_1=parent_1,parent_2=parent_2)


for i in range(100):
    print("Generation",ga.generation)
    ga.next_generation()

