from game import main
import pickle

with open("data.pkl","rb") as file:
    parent_1, parent_2 = pickle.load(file)

main([parent_1],60)