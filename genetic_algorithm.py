import random
import copy
import numpy as np
import pickle

from neural_network import NeuralNetwork
from game import main

class GeneticAlgorithm:
    generation = 0
    def __init__(self,population_size = 100,parent_1 = None, parent_2 = None):
        self.population_size = population_size
        if (parent_1,parent_2) == (None, None):
            self.population = [NeuralNetwork() for _ in range (population_size)]
        else:
            self.next_generation(parent_1 =parent_1,parent_2=parent_2)

    def selection(self):

        list_fitness = [value for key, value in main(self.population,0).items()]
        index_best_1 = list_fitness.index(max(list_fitness))
        best_score = max(list_fitness)
        best_1 = self.population[index_best_1]
        list_fitness[index_best_1] = -1
        index_best_2 = list_fitness.index(max(list_fitness))
        best_2 = self.population[index_best_2]
        print(f"Score parent 1: {best_score}")
        with open("data.pkl", "wb") as file:
            pickle.dump((best_1,best_2),file)
        return best_1,best_2

    def crossover(self,parent_1,parent_2):
        w1_parent_1 = parent_1.weight_1
        w2_parent_1 = parent_1.weight_2
        b1_parent_1 = parent_1.bias_1
        b2_parent_1 = parent_1.bias_2

        w1_parent_2 = parent_2.weight_1
        w2_parent_2 = parent_2.weight_2
        b1_parent_2 = parent_2.bias_1
        b2_parent_2 = parent_2.bias_2

        crossover_w1 = np.random.choice([True,False], parent_1.weight_1.shape)
        w1_child = w1_parent_1.copy()
        w1_child[crossover_w1] = w1_parent_2[crossover_w1]

        crossover_w2 = np.random.choice([True,False], parent_1.weight_2.shape)
        w2_child = w2_parent_1.copy()
        w2_child[crossover_w2] = w2_parent_2[crossover_w2]

        crossover_b1 = np.random.choice([True,False], parent_1.bias_1.shape)
        b1_child = b1_parent_1.copy()
        b1_child[crossover_b1] = b1_parent_2[crossover_b1]

        crossover_b2 = np.random.choice([True,False], parent_1.bias_2.shape)
        b2_child = b2_parent_1.copy()
        b2_child[crossover_b2] = b2_parent_2[crossover_b2]

        child = NeuralNetwork()
        child.weight_1 = w1_child
        child.weight_2 = w2_child
        child.bias_1 = b1_child
        child.bias_2 = b2_child
        return child

    def mutation(self,child):
        mask_w1 = np.random.choice([True,False],child.weight_1.shape,p = [0.1,0.9])
        child.weight_1[mask_w1] += np.random.uniform(-0.2,0.2,child.weight_1.shape)[mask_w1]

        mask_w2 = np.random.choice([True,False],child.weight_2.shape,p = [0.1,0.9])
        child.weight_2[mask_w2] += np.random.uniform(-0.2,0.2,child.weight_2.shape)[mask_w2]

        mask_b1 = np.random.choice([True,False],child.bias_1.shape,p = [0.1,0.9])
        child.bias_1[mask_b1] += np.random.uniform(-0.2,0.2,child.bias_1.shape)[mask_b1]

        mask_b2 = np.random.choice([True,False],child.bias_2.shape,p = [0.1,0.9])
        child.bias_2[mask_b2] += np.random.uniform(-0.2,0.2,child.bias_2.shape)[mask_b2]


    def next_generation(self,parent_1 = None, parent_2 = None):
        GeneticAlgorithm.generation += 1
        if (parent_1, parent_2) == (None, None):
            parent_1, parent_2 = self.selection()
        self.population = [self.crossover(parent_1,parent_2) for _ in range(100)]
        for child in self.population:
            self.mutation(child)

