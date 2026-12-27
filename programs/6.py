import pandas as pd

def find_s_algorithm(file_path):
    data = pd.read_csv(file_path)
    print("Training data:", data, sep="\n")
    hypothesis = None
    for row in data.itertuples(index=False, name=None):
        if str(row[-1]).strip().lower() != "yes":
            continue
        if hypothesis is None:
            hypothesis = list(row[:-1])
        else:
            for i, value in enumerate(row[:-1]):
                if hypothesis[i] != value:
                    hypothesis[i] = "?"
    return hypothesis

hypothesis = find_s_algorithm("training_data.csv")
print("The final hypothesis is:", hypothesis)
